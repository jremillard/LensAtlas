"""US11860348B2/example-4: zoom lens, 23 elements, 205 to 390 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d10, d14, d32, d36
    1: (205.0, 4.1, 6.02, 1.0, 11.89, 55.8, 3.72, 66.27),
    2: (282.75, 4.1, 4.38, 34.37, 6.28, 28.04, 4.3, 65.69),
    3: (390.0, 4.1, 3.18, 66.02, 1.67, 1.0, 1.0, 68.99),
}


def rows(d6, d10, d14, d32, d36):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (192.768, 10.01, (1.59349, 67)),  # 1
        (-565.95, 29.08, None),
        (130.79, 11.87, (1.43387, 95.1)),
        (-249.363, 0.61, None),
        (-240.07, 2.4, (1.6134, 44.3)),  # 5
        (161.424, d6, None),
        (102.744, 2.4, (1.755, 52.3)),
        (62.69, 8.3, None),
        (-137.352, 2.0, (1.59282, 68.6)),
        (356.484, d10, None),  # 10
        (103.405, 3.92, (1.85478, 24.8)),
        (374.851, 2.78, None),
        (-205.18, 2.0, (1.59282, 68.6)),
        (289.058, d14, None),
        (134.709, 5.51, (1.43875, 94.7)),  # 15
        (-294.584, 0.2, None),
        (65.635, 6.62, (1.497, 81.5)),
        (444.827, 29.83, None),
        (0.0, 0.01, None),  # 19: stop
        (68.881, 3.53, (1.497, 81.5)),  # 20
        (167.836, 2.46, None),
        (-145.136, 2.0, (1.72916, 54.1)),
        (44.979, 3.63, None),
        (101.451, 1.8, (1.83481, 42.7)),
        (62.708, 5.73, (1.497, 81.5)),  # 25
        (-124.805, 0.15, None),
        (99.323, 2.91, (1.804, 46.5)),
        (920.217, 3.78, None),
        (-77.925, 1.8, (1.72047, 34.7)),
        (-291.757, 0.14, None),  # 30
        (72.543, 7.03, (1.497, 81.5)),
        (-63.811, d32, None),
        (67.818, 1.8, (1.92286, 20.9)),
        (49.926, 2.84, None),
        (-418.819, 1.3, (1.497, 81.5)),  # 35
        (60.744, d36, None),
        (169.755, 2.0, (1.497, 81.5)),
        (54.274, 1.79, None),
        (87.282, 3.82, (1.738, 32.3)),
        (-2061.573, 0.15, None),  # 40
        (70.343, 7.19, (1.6134, 44.3)),
        (-88.421, 0.2, None),
        (-172.56, 2.0, (1.497, 81.5)),
        (84.236, 4.18, None),
        (-98.387, 2.0, (1.59282, 68.6)),  # 45
        (311.306, 46.68, None),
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
