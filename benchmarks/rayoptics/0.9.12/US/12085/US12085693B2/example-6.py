"""Miniature camera lens, 6 elements, 1.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.8813, -0.0005118, 1.9127e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1774, 0.0012235, -0.0098278, 0.0, 0.0, 0.0, 0.0),
    3: (-11.249, 0.0045198, 2.7472e-05, 0.0, 0.0, 0.0, 0.0),
    4: (1.7793, 0.17496, -0.039243, 0.0, 0.0, 0.0, 0.0),
    8: (-0.423, 0.00087315, -1.0572, 5.9127, -16.905, 14.503, 0.0),
    9: (-0.0091, 0.39381, -1.6635, 4.1152, -6.6907, 2.2468, 0.0),
    10: (-1.9649, 0.42454, -1.3171, 2.0226, -2.5066, 0.0, 0.0),
    11: (-91.8192, 0.1195, -0.037646, -0.091249, -0.051741, 4.9806e-29, 0.0),
    12: (-21.8519, 0.17216, -0.37902, 0.49725, -0.41001, 0.18106, -0.03348),
    13: (8.1008, -0.030309, 0.12582, -0.24607, 0.26178, -0.14476, 0.033125),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.9265, 0.9691, 1.55),  # 1
    (1.2854, 1.4074, None),
    (-2.2734, 0.4484, 1.55),
    (1.6025, 0.1465, None),
    (1.434, 1.1076, 1.75),  # 5
    (-6.2814, 0.047, None),
    (0.0, 0.0388, None),
    (2.2281, 0.5515, 1.55),
    (-1.166, 0.0721, None),
    (-1.5344, 0.244, 1.67),  # 10
    (9.4652, 0.3464, None),
    (1.8362, 0.5314, 1.55),
    (11.6924, 1.484, None),  # 13
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
