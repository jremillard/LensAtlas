"""US9253382B2/example-1: zoom lens, 15 elements, 56.58 to 241.47 mm, f/4.15 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (56.58, 4.15, 13.57, 7.0, 29.92, 21.9, 2.0, 4.47),
    2: (134.04, 5.15, 5.82, 38.31, 12.19, 14.16, 5.04, 26.9),
    3: (241.47, 5.88, 3.24, 58.0, 1.0, 17.23, 4.0, 36.06),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.822, 4.04, (1.48749, 70.2)),  # 1
        (-1012.039, 0.15, None),
        (103.585, 1.5, (1.65412, 39.7)),
        (40.402, 6.21, (1.48749, 70.2)),
        (309.896, d5, None),  # 5
        (-175.936, 1.0, (1.72916, 54.7)),
        (21.469, 3.11, (1.84666, 23.8)),
        (56.355, 1.83, None),
        (-46.811, 1.0, (1.804, 46.6)),
        (301.065, d10, None),  # 10
        (60.758, 3.11, (1.618, 63.3)),
        (-57.019, 7.14, None),
        (32.897, 4.48, (1.51633, 64.1)),
        (-37.17, 1.0, (1.90366, 31.3)),
        (151.138, 2.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-2306.862, 1.0, (1.7495, 35.3)),
        (37.719, 0.83, None),
        (82.429, 2.64, (1.60311, 60.6)),
        (-39.842, 0.1, None),  # 20
        (25.327, 2.34, (1.54072, 47.2)),
        (87.278, d22, None),
        (-48.163, 1.33, (1.80518, 25.4)),
        (-31.164, 4.85, None),
        (-26.539, 0.7, (1.51823, 58.9)),  # 25
        (40.439, d26, None),
        (44.282, 1.55, (1.68893, 31.1)),
        (59.437, 37.49, None),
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
