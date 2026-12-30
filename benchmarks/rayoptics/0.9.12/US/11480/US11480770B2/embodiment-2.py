"""Miniature camera lens, 7 elements, 4.075 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.3672, -0.027372, 0.033315, -0.084852, 0.10122, -0.067529, 0.022598, -0.00038958, -0.0015358, 0.0001775),
    2: (-9.1043, -0.040931, -0.0073533, 0.012676, 0.0042893, -0.00078113, -0.00095382, 0.00032143, 0.0006073, -0.00035173),
    3: (-4.2659, -0.03192, -0.0017666, 0.025061, -0.023757, 0.022112, -0.0069772, -0.0048926, 0.0041386, -0.00089734),
    4: (-188.34, -0.066896, 0.093993, -0.14696, 0.11853, -0.049485, 0.010355, -0.00097608, -8.0131e-05, 2.2031e-05),
    5: (0.91276, -0.16633, 0.22999, -0.31266, 0.28566, -0.14282, 0.022102, 0.019695, -0.013379, 0.0025619),
    6: (1.2045, -0.16031, 0.21548, -0.38134, 0.46633, -0.35559, 0.14782, -0.026142, 0.0033806, -0.0020806),
    7: (57.497, -0.048216, -0.0050263, -0.0032552, 0.016517, -0.025396, 0.0026699, 0.0025066, 0.0022351, -0.0006055),
    8: (151.91, -0.10516, 0.078914, -0.090206, 0.041852, 0.0092226, -0.017285, 0.006774, -0.0020113, 0.00061843),
    9: (-0.68918, 0.081325, -0.012347, -0.093316, 0.13194, -0.060446, 0.0059726, 0.0037865, -0.001392, 0.00015751),
    10: (0.054784, 0.083944, -0.093173, 0.081737, -0.044452, 0.020128, -0.0036952, -0.00059023, 0.00014724, 1.9033e-05),
    11: (-11.85, 0.048937, -0.098078, 0.060663, -0.035223, 0.010516, -7.9934e-06, -0.0012366, 0.00042121, -4.3887e-05),
    12: (-32.08, 0.057304, -0.046094, 0.0086995, -0.00045049, 1.7735e-05, -5.5711e-06, -2.4912e-07, 6.7356e-08, -5.2689e-10),
    13: (1.567, -0.20755, 0.080537, -0.014919, 0.0014047, -3.9694e-05, -4.0642e-06, 2.9666e-07, 3.7769e-09, -5.1441e-10),
    14: (-0.65206, -0.18655, 0.079084, -0.0273, 0.0060977, -0.00083045, 6.5273e-05, -2.8203e-06, 7.6254e-08, -1.9758e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.178, 0.305, 1.545),  # 1
    (2.643, 0.094, None),
    (2.391, 0.658, 1.4978),
    (-25.516, 0.044, None),
    (3.178, 0.2, 1.64),  # 5
    (1.949, 0.448, None),
    (10.55, 0.475, 1.545),
    (-16.988, 0.183, None),
    (-1.829, 0.246, 1.64),
    (-2.109, 0.055, None),  # 10
    (2.246, 0.527, 1.545),
    (3.142, 0.46, None),
    (5.914, 0.774, 1.5346),
    (1.824, 0.378, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.193, None),  # 16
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
