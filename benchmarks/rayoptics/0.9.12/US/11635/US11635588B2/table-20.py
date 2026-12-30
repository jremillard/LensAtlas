"""Miniature camera lens, 6 elements, 4.55 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0081, -0.0032438, 0.020826, -0.060114, 0.10464, -0.10345, 0.051445, -0.006896, -0.0037349, 0.00096387),
    2: (0.0, -0.032742, 0.010523, -0.082761, 0.28686, -0.60252, 0.76472, -0.57763, 0.23899, -0.041704),
    3: (-61.2814, -0.059275, 0.089399, -0.29255, 1.081, -2.3905, 3.1836, -2.5134, 1.0865, -0.19798),
    4: (-3.1061, -0.027625, 0.09816, -0.20094, 0.7233, -1.5809, 2.1449, -1.7432, 0.77581, -0.13509),
    5: (6.054, -0.057, 0.084159, -0.38156, 0.82282, -0.96236, 0.27441, 0.64922, -0.76219, 0.26517),
    6: (11.5319, -0.026777, -0.084994, 0.36619, -1.1126, 2.029, -2.3853, 1.7631, -0.75215, 0.14266),
    7: (-99.0, -0.047187, -0.3357, 0.92045, -1.6384, 2.0013, -1.6669, 0.91263, -0.29969, 0.044476),
    8: (99.0, 0.011199, -0.43097, 0.86773, -1.086, 0.88402, -0.44361, 0.13006, -0.02012, 0.0012315),
    9: (-99.0, 0.14871, -0.29537, 0.29854, -0.23436, 0.13185, -0.048713, 0.011017, -0.0013712, 7.1562e-05),
    10: (99.0, 0.098026, -0.11275, 0.062612, -0.027175, 0.0093224, -0.0022754, 0.00035547, -3.1419e-05, 1.1901e-06),
    11: (-1.0564, -0.18431, 0.076164, -0.03545, 0.013599, -0.0032768, 0.00047982, -4.1985e-05, 2.033e-06, -4.2145e-08),
    12: (-1.0023, -0.2057, 0.10965, -0.051901, 0.017209, -0.0037629, 0.00052739, -4.5314e-05, 2.1662e-06, -4.4048e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6132, 0.7993, 1.55),  # 1
    (4.6439, 0.1311, None),
    (12.3109, 0.25, 1.67),
    (4.7796, 0.1791, None),
    (5.6326, 0.3265, 1.55),  # 5
    (12.0275, 0.3309, None),
    (-186.0666, 0.2567, 1.65),
    (550.0, 0.3855, None),
    (-1091.7948, 0.6832, 1.67),
    (1044.5261, 0.1124, None),  # 10
    (2.6308, 0.7721, 1.64),
    (1.6634, 0.4357, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4304, None),  # 14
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
