"""Miniature camera lens, 6 elements, 4.24 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.20448, -0.0053811, 0.0025985, 0.014283, -0.071374, 0.08586, -0.037118, 0.0),
    3: (-1.0, -0.0039282, 0.044613, -0.07085, 0.084187, -0.075173, 0.02095, 0.0),
    4: (-19.988, -0.045133, 0.16772, -0.25736, 0.31392, -0.24184, 0.077222, 0.0),
    5: (-3.0532, -0.0068752, 0.15114, -0.1534, 0.13794, -0.068831, 0.033758, 0.0),
    6: (-5.1754, -0.099436, 0.048321, -0.16856, 0.22959, -0.18405, 0.059754, 0.0),
    7: (-19.997, -0.089436, 0.045007, -0.14186, 0.15361, -0.097905, 0.024715, 0.0),
    8: (3.0, -0.078556, -0.030684, 0.10303, -0.16582, 0.15759, -0.079372, 0.015336),
    9: (-7.0095, -0.046066, -0.17825, 0.15476, 0.044261, -0.090881, 0.035397, -0.0045167),
    10: (-3.0881, 0.36936, -0.78809, 0.86439, -0.52278, 0.17641, -0.031035, 0.0022105),
    11: (-2.1962, 0.17952, -0.22234, 0.16494, -0.070463, 0.017593, -0.0023872, 0.00013513),
    12: (-19.957, -0.12967, 0.01592, 0.0075505, -0.0016489, -8.9249e-05, 4.6481e-05, -3.1562e-06),
    13: (-6.0159, -0.058438, 0.014974, -0.0027991, 0.00014802, 3.7095e-05, -7.7588e-06, 4.5383e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.419, None),  # 1
    (1.601, 0.661, 1.544),
    (0.0, 0.049, None),
    (10.305, 0.251, 1.633),
    (2.399, 0.444, None),  # 5
    (7.935, 0.412, 1.544),
    (7.531, 0.209, None),
    (-52.184, 0.48, 1.544),
    (-3.755, 0.154, None),
    (-1.497, 0.31, 1.607),  # 10
    (-1.765, 0.102, None),
    (2.331, 0.942, 1.535),
    (1.452, -0.45, None),
    (0.0, 1.0, None),
    (0.0, 0.2, 1.517),  # 15
    (0.0, 0.429, None),  # 16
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
