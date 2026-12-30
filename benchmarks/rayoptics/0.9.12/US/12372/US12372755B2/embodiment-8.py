"""Miniature camera lens, 5 elements, 1.63 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    2: (-1.3927, 0.42481, -17.489, 378.97, -5006.9, 42696.0, -255140.0, 1130000.0, -3623600.0, 7248100.0, -6434600.0),
    3: (-117.5, 0.20172, -34.406, 871.37, -13668.0, 134630.0, -852490.0, 3459500.0, -8670100.0, 12159000.0, -7242900.0),
    4: (-90.373, -0.64887, 10.186, -332.34, 4706.7, -40369.0, 218140.0, -728530.0, 1419100.0, -1404000.0, 478180.0),
    5: (-34.028, 0.51318, -4.5547, 9.6584, 79.598, -893.59, 4232.4, -11097.0, 15588.0, -9785.6, 1369.9),
    6: (6.835, -0.30853, -3.1947, 68.573, -651.85, 3904.1, -15556.0, 40715.0, -67310.0, 63593.0, -25852.0),
    7: (56.338, 0.16598, -16.186, 249.14, -2405.3, 14978.0, -61289.0, 163490.0, -273360.0, 259840.0, -106920.0),
    8: (-80.001, 0.33114, -2.0818, 6.2738, 13.875, -329.69, 1905.2, -5872.6, 10239.0, -9362.0, 3430.5),
    9: (-3.2925, -0.14604, -0.58531, 12.482, -109.68, 578.68, -1792.0, 3365.8, -3782.8, 2331.7, -603.76),
    10: (-24.521, -0.31068, -2.035, 7.8575, -15.29, 19.828, -17.17, 9.4963, -3.069, 0.44706, 0.0),
    11: (-4.1081, -0.59822, 0.90138, -1.1602, 1.2158, -1.0506, 0.69903, -0.32205, 0.088356, -0.010599, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.07, None),  # 1
    (1.128, 0.3, 1.54),
    (4.314, 0.11, None),
    (2.554, 0.18, 1.66),
    (1.576, 0.07, None),  # 5
    (3.197, 0.23, 1.54),
    (5.413, 0.12, None),
    (-3.063, 0.37, 1.54),
    (-0.491, 0.03, None),
    (1.028, 0.26, 1.54),  # 10
    (0.361, 0.41, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.14, None),  # 13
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
