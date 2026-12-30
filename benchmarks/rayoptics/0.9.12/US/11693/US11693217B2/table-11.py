"""Wide-angle lens, 5 elements, 2.04 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (99.0, -0.015606, -0.00065877, -3.5035e-06, -1.3004e-05, 1.9728e-06, -5.4221e-06, -3.5314e-06, -6.5625e-06, -2.8641e-06),
    2: (2.7251, -0.052413, 0.0040426, -0.00069542, 8.9541e-05, -2.0332e-05, 2.9164e-06, 3.2463e-06, 3.0592e-07, 3.3179e-06),
    3: (-20.6995, -0.085198, 0.019755, -0.0015358, -0.00096166, 0.00038158, -2.094e-05, 1.275e-05, -1.7577e-05, -1.1905e-06),
    4: (-7.0911, -0.039399, 0.011424, -0.002926, -0.0011573, -0.00019205, -0.00032804, -3.9457e-05, -3.3316e-05, -5.6867e-06),
    5: (-29.6146, 0.06406, 0.020232, -0.0028745, 9.4534e-05, 0.00022394, -0.00029485, -0.00016102, 5.6484e-05, 1.2766e-05),
    6: (-0.4155, 0.089895, 0.11286, -0.015321, 0.006057, -0.0011752, 0.0029386, -6.8145e-05, -4.9013e-05, -0.00016407),
    7: (0.4944, -0.067541, 0.12792, -0.018121, 0.0026906, -0.0016158, 0.0017088, -0.00040479, 4.2914e-05, 3.1859e-05),
    8: (-0.4969, 0.69729, -3.0275, 5.121, -4.7467, 4.4424, -5.0465, 4.0392, -1.6908, 0.28018),
    9: (-55.3559, -0.39446, 0.040882, -0.022417, -0.10842, 0.055223, -0.025091, 0.01771, -0.010737, 0.015127),
    10: (11.29, -0.17776, -0.41042, 0.092789, -0.091903, 0.064504, -0.025746, 0.0096977, -0.0090833, 0.0036216),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-171.6969, 0.4185, 1.55),  # 1
    (-1.7409, 0.1636, None),
    (1.4568, 0.2371, 1.68),
    (1.1813, 0.2085, None),
    (-3.239, 0.6874, 1.55),  # 5
    (-0.9069, 0.1109, None),
    (-1.2787, 0.15, 1.67),
    (-1.1511, 0.2886, None),
    (-2.0553, 0.7826, 1.54),
    (-10.0, 0.35, None),  # 10
    (0.0, 0.1878, 1.52),
    (0.0, 0.1, None),  # 12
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
