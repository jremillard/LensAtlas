"""Miniature camera lens, 6 elements, 6.4 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.9403, 0.078474, -0.050377, 0.16484, -0.37817, 0.54463, -0.4865, 0.26189, -0.077795, 0.0097526),
    2: (-37.8763, -0.51426, 2.769, -8.1069, 15.561, -20.129, 17.312, -9.4414, 2.9384, -0.39549),
    3: (49.3094, -0.55061, 2.7874, -8.1335, 15.555, -20.124, 17.441, -9.6572, 3.0695, -0.42356),
    4: (-99.0, -0.081449, 0.87406, -3.0324, 5.9446, -7.5527, 6.5657, -3.8644, 1.3866, -0.22469),
    6: (-98.7487, 0.29717, 0.20857, -2.5915, 7.5454, -12.736, 14.092, -10.029, 4.0882, -0.70578),
    7: (-99.0, 0.38668, -0.51595, -0.82652, 5.2734, -11.338, 13.521, -8.5761, 1.959, 0.24406),
    8: (50.0, -0.048907, -0.50562, 1.7263, -5.8409, 15.412, -26.442, 27.816, -16.63, 4.3305),
    9: (17.7559, -0.02824, -0.15356, 0.42576, -0.71846, 1.577, -2.5271, 2.2781, -1.083, 0.21141),
    10: (28.4236, -0.083633, 0.028065, -0.029802, 0.0059752, 0.022595, -0.018599, 0.0059639, -0.00085461, 4.3438e-05),
    11: (-6.3439, -0.078305, 0.045616, -0.034752, 0.013936, -4.4714e-05, -0.0024545, 0.0011084, -0.00022315, 1.769e-05),
    12: (6.635, -0.066428, 0.033329, -0.013324, 0.0099884, -0.0067978, 0.0026354, -0.00056639, 6.414e-05, -3.0171e-06),
    13: (-26.3478, -0.075016, 0.03139, -0.018379, 0.01086, -0.0039111, 0.00076862, -7.5298e-05, 2.68e-06, 2.2734e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6712, 0.9275, 1.55),  # 1
    (-64.5704, 0.0303, None),
    (20.8538, 0.33, 1.68),
    (30.0973, 0.12, None),
    (0.0, 0.0508, None),  # 5
    (-4.2021, 0.279, 1.55),
    (110.6004, 0.3179, None),
    (234.064, 0.279, 1.68),
    (4.7037, 0.8967, None),
    (11.7089, 0.279, 1.55),  # 10
    (3.1581, 0.5243, None),
    (7.7656, 0.6945, 1.68),
    (9.125, 0.2746, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5053, None),  # 15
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
