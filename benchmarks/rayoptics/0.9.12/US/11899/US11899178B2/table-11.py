"""Miniature camera lens, 6 elements, 8.92 mm, f/1.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00066631, -8.1899e-05, 8.1485e-05, -6.7365e-05, 3.1903e-05, -9.7734e-06, 2.0547e-06, -3.0606e-07, 3.2682e-08),
    2: (0.0, 0.0087199, -0.0052953, 0.0012431, 1.3395e-05, -0.00010182, 3.3803e-05, -6.2061e-06, 7.44e-07, -6.0954e-08),
    3: (0.0, 0.017442, -0.0091541, 0.003199, -0.001137, 0.00049094, -0.00018753, 5.1118e-05, -9.6047e-06, 1.2516e-06),
    4: (0.0, 0.022521, -0.014316, 0.0079697, -0.0050878, 0.0028349, -0.001111, 0.00028951, -4.9377e-05, 5.2933e-06),
    5: (0.0, 0.013116, -0.0096364, 0.0052592, -0.0030205, 0.0014373, -0.00044327, 6.9948e-05, 1.1765e-06, -2.9589e-06),
    6: (0.0, 0.0022026, 8.0884e-05, -0.00097746, 0.00096991, -0.00065378, 0.00032238, -0.0001157, 3.0097e-05, -5.6472e-06),
    7: (0.0, -0.023195, 0.0028061, 0.0014386, -0.0041164, 0.005243, -0.0042096, 0.0023097, -0.00089529, 0.00024777),
    8: (0.0, -0.035637, 0.0027457, 0.0052152, -0.016381, 0.026627, -0.028384, 0.020947, -0.010972, 0.0041102),
    9: (0.0, -0.012255, -0.0011475, -0.0051074, 0.015291, -0.029655, 0.037667, -0.032873, 0.020211, -0.0088341),
    10: (0.0, -0.029939, 0.013906, -0.0016766, -0.0079974, 0.012106, -0.0107, 0.0065684, -0.0029018, 0.00092702),
    11: (0.0, -0.050432, 0.022038, -0.00093641, -0.0094854, 0.012277, -0.009844, 0.0056113, -0.0023321, 0.00070746),
    12: (0.0, -0.042133, 0.016127, -0.012038, 0.012108, -0.010154, 0.0061677, -0.0026899, 0.00084855, -0.00019397),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.7111, 1.5972, 1.54),  # 1
    (11.1186, 0.1804, None),
    (5.3646, 0.5023, 1.68),
    (3.8823, 0.1019, None),
    (3.8755, 1.8095, 1.54),  # 5
    (-99.0, 0.5947, None),
    (4.6661, 0.4864, 1.67),
    (2.2683, 1.717, None),
    (-99.0, 1.1892, 1.68),
    (-4.608, 0.2966, None),  # 10
    (-42.3551, 1.3191, 1.68),
    (4.6832, 0.4009, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3149, None),  # 14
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
