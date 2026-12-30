"""Miniature camera lens, 5 elements, 2.09 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-43.835, 0.27566, -0.2224, 0.18358, -0.11799, 0.058138, -0.019797, 0.0029249),
    3: (-96.323, 0.56309, -0.16557, -1.4312, 6.0508, -10.881, 10.041, -3.7836),
    5: (15.555, -0.05111, 0.645, -8.5859, 48.424, -144.43, 208.61, -110.44),
    6: (-1.0786, 0.17522, -0.84498, 2.5421, -6.4535, 10.499, -9.8897, 3.8626),
    7: (-3.7668, -0.069378, -0.48265, 2.0773, -5.2584, 7.4733, -5.6422, 1.7075),
    8: (-1.7276, -0.24742, 0.37827, -0.56206, 0.6082, -0.43195, 0.17236, -0.029095),
    9: (2.8353, 0.1866, -0.32396, 0.5069, -0.42056, 0.19432, -0.046125, 0.0037759),
    10: (-1.3299, 0.20213, -0.39775, 0.51104, -0.42728, 0.23474, -0.070387, 0.0084309),
    11: (-15.51, -0.10223, -0.18146, 0.28721, -0.20483, 0.077155, -0.014506, 0.001073),
    12: (-4.0931, -0.16026, 0.082256, -0.026504, 0.0045528, -0.00030455, -1.6953e-05, 2.675e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-2.965, 0.303, 1.54),
    (-21.246, 0.653, None),
    (0.0, -0.011, None),
    (4.138, 0.93, 1.54),  # 5
    (-1.161, 0.03, None),
    (3.088, 0.272, 1.66),
    (1.457, 0.389, None),
    (-3.237, 0.945, 1.54),
    (-0.919, 0.079, None),  # 10
    (1.927, 0.505, 1.66),
    (0.767, 0.5, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.325, None),  # 14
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
