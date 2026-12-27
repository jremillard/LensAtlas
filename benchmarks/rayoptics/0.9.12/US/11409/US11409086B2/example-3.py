"""US11409086B2/example-3: zoom lens, 16 elements, 51.6 to 242.99 mm, f/4.63 to 6.33. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.6, 4.63, 16.2, 11.8, 37.219, 3.874, 34.5, 15.441),
    2: (86.5, 5.23, None, 36.104, 24.327, 5.974, 29.709, 23.366),
    3: (242.99, 6.33, None, 75.112, 3.0, 3.0, 25.227, 41.94),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.79135, 4.163, (1.5168, 64.1)),  # 1
        (-21581.116, 0.2, None),
        (106.31189, 2.3, (1.60342, 38)),
        (40.99918, 5.805, (1.48749, 70.3)),
        (217.68087, d5, None),  # 5
        (116.23286, 1.4, (1.7859, 44.2)),
        (34.74553, 2.7, None),
        (-36.5635, 1.4, (1.7859, 44.2)),
        (58.57482, 2.025, (1.94595, 18)),
        (-215.47554, d10, None),  # 10
        (78.51586, 4.305, (1.497, 81.6)),
        (-24.01014, 1.3, (2.001, 29.1)),
        (-69.47425, 0.1, None),
        (37.52112, 2.769, (1.744, 44.8)),
        (356.77312, 2.0, None),  # 15
        (0.0, 9.567, None),  # 16: stop
        (66.52484, 1.3, (1.95, 29.4)),
        (29.40073, 1.3, None),
        (135.60665, 2.35, (1.79952, 42.1)),
        (-56.95917, 0.1, None),  # 20
        (30.0865, 2.35, (1.62299, 58.1)),
        (114.10158, d22, None),
        (36.98, 2.7, (1.79504, 28.7)),
        (-38.17047, 1.4, (1.8044, 39.6)),
        (21.71795, d25, None),  # 25
        (-58.0, 3.4, (1.53172, 48.8)),
        (-21.24736, 0.598, None),
        (-27.04205, 1.15, (1.91082, 35.2)),
        (-112.40885, d29, None),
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
