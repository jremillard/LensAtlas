"""US11860348B2/example-6: zoom lens, 25 elements, 305 to 774.99 mm, f/8.09 to 8.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d8, d12, d16, d34, d38
    1: (305.0, 8.09, 4.06, 45.7, 28.93, 54.77, 1.14, 26.39),
    2: (485.95, 8.1, 2.55, 88.03, 13.6, 27.77, 6.17, 21.36),
    3: (774.99, 8.1, 1.6, 126.95, 1.45, 1.0, 1.0, 26.53),
}


def rows(d8, d12, d16, d34, d38):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (600.0, 3.2, (1.48749, 70.2)),  # 1
        (800.0, 0.3, None),
        (179.672, 10.9, (1.43387, 95.1)),
        (-495.656, 53.46, None),
        (182.557, 6.46, (1.43387, 95.1)),  # 5
        (-829.929, 1.62, None),
        (-348.214, 2.0, (1.6134, 44.3)),
        (297.573, d8, None),
        (763.38, 2.0, (1.497, 81.5)),
        (68.234, 4.36, None),  # 10
        (-103.778, 2.0, (1.59282, 68.6)),
        (401.764, d12, None),
        (120.486, 2.9, (1.80518, 25.4)),
        (-2121.523, 0.48, None),
        (-351.633, 2.0, (1.59282, 68.6)),  # 15
        (218.545, d16, None),
        (100.125, 3.78, (1.43875, 94.7)),
        (-414.245, 0.33, None),
        (67.984, 3.87, (1.43875, 94.7)),
        (498.481, 21.57, None),  # 20
        (0.0, 0.22, None),  # 21: stop
        (68.761, 3.34, (1.497, 81.5)),
        (352.445, 1.06, None),
        (-199.283, 2.0, (1.804, 46.5)),
        (49.295, 5.69, None),  # 25
        (93.5, 2.0, (1.72916, 54.7)),
        (53.934, 4.71, (1.497, 81.5)),
        (-119.758, 0.25, None),
        (118.985, 2.11, (1.804, 46.5)),
        (461.369, 3.04, None),  # 30
        (-84.524, 2.0, (1.963, 24.1)),
        (-584.778, 0.15, None),
        (100.248, 4.51, (1.59551, 39.2)),
        (-70.014, d34, None),
        (250.325, 2.0, (1.83481, 42.7)),  # 35
        (98.568, 1.17, None),
        (1834.762, 2.0, (1.76385, 48.5)),
        (213.695, d38, None),
        (-94.335, 1.4, (1.804, 46.5)),
        (79.557, 0.99, None),  # 40
        (67.956, 3.69, (1.6134, 44.3)),
        (-67.668, 55.54, None),
        (767.812, 1.8, (1.43875, 94.7)),
        (43.459, 5.35, (1.6134, 44.3)),
        (-83.139, 0.56, None),  # 45
        (-62.127, 2.0, (1.43875, 94.7)),
        (456.486, 2.01, None),
        (-59.541, 2.0, (1.497, 81.5)),
        (-307.18, 100.04, None),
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
