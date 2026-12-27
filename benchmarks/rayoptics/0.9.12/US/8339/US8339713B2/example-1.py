"""US8339713B2/example-1: zoom lens, 17 elements, 56.09 to 293.9 mm, f/4.63 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d29
    1: (56.09, 4.63, 14.76, 4.35, 39.77, 40.201572),
    2: (129.95, 4.91, None, 43.24, 24.45, 44.876334),
    3: (293.9, 5.88, None, 55.74, 2.35, 68.185191),
}


def rows(d5, d10, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (267.2708, 4.4, (1.5168, 64.1)),  # 1
        (-267.2701, 0.2, None),
        (76.5471, 2.0, (1.78472, 25.68)),
        (52.6873, 8.2, (1.497, 81.54)),
        (1207.6009, d5, None),  # 5
        (-246.6847, 1.2, (1.741, 52.67)),
        (19.6258, 3.8, (1.84666, 23.78)),
        (44.5733, 3.4, None),
        (-41.212, 1.2, (1.804, 46.57)),
        (-357.8603, d10, None),  # 10
        (0.0, 1.8, None),  # 11: stop
        (70.0435, 3.1, (1.6968, 55.52)),
        (-211.0, 0.2, None),
        (69.6788, 3.1, (1.6968, 55.52)),
        (-230.0, 0.2, None),  # 15
        (52.691, 4.8, (1.497, 81.54)),
        (-52.6889, 1.2, (1.90366, 31.27)),
        (43.1764, 0.2, None),
        (29.0997, 4.6, (1.56384, 60.67)),
        (-547.7122, 17.2, None),  # 20
        (522.7391, 1.1, (1.7725, 49.61)),
        (17.943, 1.9, (2.00069, 25.46)),
        (28.0061, 3.2, None),
        (49.1627, 4.5, (1.64769, 33.8)),
        (-28.8622, 3.0, (1.72, 50.23)),  # 25
        (-52.2713, 2.8, None),
        (-26.8616, 4.0, (1.48749, 70.41)),
        (-15.4005, 1.0, (1.801, 34.96)),
        (-36.4531, d29, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
