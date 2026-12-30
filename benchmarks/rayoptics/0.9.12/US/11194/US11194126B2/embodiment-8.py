"""Infrared lens, 5 elements, 0.74 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 5
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.0419, -0.00070793, 0.00040931, -4.4892e-05, 2.3976e-05, 0.0, 0.0, 0.0),
    2: (-1.8729, 0.52447, -0.35985, 0.27573, -0.10468, 0.0047892, 0.0, 0.0),
    3: (20.463, -0.14968, -0.092746, -0.075139, 0.026124, 0.0, 0.0, 0.0),
    4: (-70.053, -0.72665, 1.1324, 0.069249, -1.8511, 0.0, 0.0, 0.0),
    6: (-7.3994, -0.49888, 1.1182, -0.47676, -7.0356, 16.406, -16.718, 0.0),
    7: (-0.68229, 0.7737, -3.3035, 12.496, -35.353, 45.285, -22.837, 0.0),
    8: (2.1175, -0.45533, 0.078637, 2.047, -1.9677, -21.298, 28.679, 0.0),
    9: (-7.2034, -0.59351, 1.1314, -2.9623, 4.4137, -4.0322, 1.9848, -0.38229),
    10: (1.978, -0.21266, 0.11499, -0.69089, 0.96324, -0.79438, 0.27962, -0.036881),
    11: (-1.0023, 0.20321, -0.04113, 0.66517, -1.315, 1.0597, -0.41166, 0.063205),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.995, 0.507, 1.641),  # 1
    (0.606, 1.206, None),
    (4.583, 1.446, 1.641),
    (-3.676, 0.068, None),
    (0.0, 0.02, None),  # 5
    (2.498, 0.716, 1.567),
    (-0.716, 0.021, None),
    (-1.331, 0.421, 1.641),
    (0.961, 0.099, None),
    (1.873, 0.739, 1.535),  # 10
    (-0.92, 1.188, None),  # 11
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
