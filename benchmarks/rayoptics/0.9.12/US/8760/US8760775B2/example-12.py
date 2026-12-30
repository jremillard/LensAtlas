"""Miniature camera lens, 5 elements, 3.72 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.77062, -0.1649693, 2.308941, -2.74853, -18.27123, 89.81809, -152.9078, 35.66399, 148.8723, 38.46606, -387.1134, 417.6656, -669.2732, 1011.14, -531.772),
    2: (99.0, -0.1027575, 0.4876298, -0.5393148, -11.54791, 59.58228, -120.0216, 81.12183, 52.90707, -94.12747, 105.728, -241.2053, 180.1828, 92.68369, -109.9693),
    3: (-93.9839, 0.1341758, -1.769417, 3.547172, 3.919232, -21.28926, 15.38921, 36.93521, -75.84246, 71.90476, -99.79174, 110.4388, -9.558598, -62.21776, 27.85871),
    4: (-91.56654, 0.01085215, -0.2909028, 0.67869, 0.5485272, -2.540507, 9.943509, -18.40351, 5.642586, 9.228114, 21.79554, -42.58061, 6.726425, 12.95094, -3.692581),
    5: (-101.0, -0.09153486, 0.6884405, -3.806616, 9.62057, -17.83673, 30.59755, -37.77835, 12.59497, 70.51507, -214.8982, 323.3754, -246.5023, 73.24457, 0.3880077),
    6: (-21.59157, -0.0383206, -0.03232582, -1.409893, 5.96013, -21.26442, 52.72953, -60.31045, -22.22917, 118.425, -31.28466, -181.6737, 234.9377, -112.0974, 18.35586),
    7: (-31.71214, -0.1589255, 0.407978, -3.137454, 5.561195, -1.595098, -3.795642, -9.013408, 18.66781, 6.079469, -17.0441, -19.41642, 37.16485, -16.06917, 1.44872),
    8: (-12.15832, -0.5430561, 0.1664114, 0.1083051, -0.4140871, -0.04146393, 0.6956094, -0.3203762, -0.3182083, 0.177024, 0.126776, -0.01794121, -0.09873933, 0.05168788, -0.007180941),
    9: (-10.359003, -0.3419356, -0.9951604, 0.2437005, 1.706766, 0.3246712, -3.8258, 4.567384, -3.662177, 2.563702, -1.328371, 0.3950436, -0.04143013, -0.006513651, 0.00147454),
    10: (-4.928518, 0.00849435, -1.468381, 1.747415, 0.1798645, -0.9693141, -0.06052564, 0.4469324, -0.01101005, -0.1191688, -0.0106267, 0.04266029, -0.01280811, 0.0003185609, 0.0002226824),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2092, 0.4154, 1.533914),  # 1
    (-56.5328, 0.1, None),
    (-2.4297, 0.3499, 1.633506),
    (271.5875, 0.1238, None),
    (2.8489, 0.3998, 1.533914),  # 5
    (8.4654, 0.6943, None),
    (8.4586, 0.4999, 1.533914),
    (1.0131, 0.0999, None),
    (0.9919, 0.3998, 1.533914),
    (1.3288, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.289314, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
