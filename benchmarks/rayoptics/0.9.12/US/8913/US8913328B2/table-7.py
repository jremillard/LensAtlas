"""US8913328B2/table-7: zoom lens, 17 elements, 15.45 to 43.65 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d15, d21, d36
    1: (15.45, 2.9, 17.4, 1.18, 12.29, 3.98, 0.525545),
    2: (26.01, 2.9, 10.1, 8.11, 8.1, 1.24, 0.52653),
    3: (43.65, 2.9, 6.0, 12.04, 1.3, 4.11, 0.528155),
}


def rows(d8, d15, d21, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-70.023, 1.0, (1.6727, 32.2)),  # 1
        (63.228, 0.47, None),
        (92.238, 4.34, (1.43875, 95)),
        (-42.845, 0.1, None),
        (41.812, 3.6, (1.48749, 70.4)),  # 5
        (-170.942, 4.0, None),
        (23.765, 3.61, (1.497, 81.6)),
        (277.785, d8, None),
        (760.281, 1.0, (1.62041, 60.3)),
        (15.575, 0.98, None),  # 10
        (-104.588, 1.0, (1.755, 52.3)),
        (7.52, 2.53, (1.74077, 27.8)),
        (126.244, 2.1, None),
        (-18.122, 0.8, (1.8042, 46.5)),
        (-92.634, d15, None),  # 15
        (0.0, 0.2, None),  # 16: stop
        (-52374.977, 1.39, (1.72916, 54.7)),
        (-33.169, 0.1, None),
        (33.599, 2.26, (1.48749, 70.4)),
        (-16.665, 0.8, (1.84666, 23.8)),  # 20
        (-44.087, d21, None),
        (15.2, 1.33, (1.603, 65.5)),
        (44.924, 0.1, None),
        (6.613, 3.12, (1.497, 81.6)),
        (-36.498, 0.9, (1.56384, 60.8)),  # 25
        (5.121, 3.19, None),
        (23.799, 1.7, (1.75211, 25)),
        (-22.589, 2.39, None),
        (-9.256, 0.8, (1.80518, 25.5)),
        (22.697, 0.15, None),  # 30
        (12.247, 2.51, (1.48749, 70.4)),
        (-14.816, 5.48, None),
        (0.0, 0.55, (1.51633, 64.1)),
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
