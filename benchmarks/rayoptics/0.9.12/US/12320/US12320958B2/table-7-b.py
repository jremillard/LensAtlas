"""Wide-angle lens, 6 elements, 3.23 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0493, -0.021861, 0.71577, -7.86, 53.374, -223.3, 584.08, -927.07, 815.83, -304.65, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (5.4497, -0.086307, -0.080849, -0.5125, 8.1854, -53.497, 203.27, -463.87, 592.8, -328.6, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-90.0, -0.12198, 0.19588, -1.3877, 2.1191, 31.993, -187.83, 433.62, -448.57, 154.74, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (71.8599, -0.028228, -0.52222, 9.872, -92.234, 482.76, -1475.1, 2621.0, -2495.1, 976.35, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-32.234, -0.18132, 0.26623, -0.18194, -19.34, 132.23, -419.91, 712.75, -603.9, 191.26, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-47.1433, -1.4712e-07, -0.1407, 1.1091, -9.2998, 38.69, -92.795, 133.35, -106.79, 36.537, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (90.0, -0.25432, 2.4809, -32.361, 281.21, -1629.8, 6450.0, -17663.0, 33413.0, -42807.0, 35421.0, -17069.0, 3636.2, 0.0, 0.0),
    8: (-1.0003, -0.12658, -1.456, 17.47, -123.13, 563.87, -1749.7, 3746.4, -5536.9, 5543.4, -3586.7, 1352.3, -225.49, 0.0, 0.0),
    9: (76.459, -0.25426, 0.19497, -0.35911, -1.7106, 12.077, -33.287, 52.825, -51.919, 31.659, -11.897, 3.4352, -1.4703, 0.60973, -0.10623),
    10: (1.4607, -0.41838, 1.0581, -2.6368, 4.3388, -3.0234, -3.246, 11.086, -14.327, 11.282, -5.876, 2.0414, -0.45666, 0.05967, -0.0034683),
    11: (-12.4695, -1.0077, 1.282, -1.0686, 0.70634, -0.39484, 0.1849, -0.069108, 0.019718, -0.0041671, 0.00063601, -6.7847e-05, 4.7861e-06, -2.0017e-07, 3.7499e-09),
    12: (-4.4908, -0.50776, 0.75075, -0.77246, 0.57626, -0.31549, 0.1275, -0.038194, 0.0084829, -0.0013889, 0.00016515, -1.3852e-05, 7.7573e-07, -2.5983e-08, 3.9279e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2909, 0.3779, 1.54),  # 1
    (2.7172, 0.1357, None),
    (-26.494, 0.1746, 1.67),
    (-13.5072, 0.019, None),
    (6.131, 0.21, 1.67),  # 5
    (3.1584, 0.1516, None),
    (-85.1715, 0.4382, 1.54),
    (-3.1283, 0.471, None),
    (-13.1857, 0.3804, 1.6),
    (-3.5176, 0.3673, None),  # 10
    (1.4019, 0.3341, 1.53),
    (0.7059, 0.3594, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4008, None),  # 14
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
