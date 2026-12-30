"""Miniature camera lens, 6 elements, 3.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1562, -0.040774, -0.010166, -0.002725, -0.00041856, -5.3793e-05, 4.733e-05, 5.5138e-06, 1.5182e-05, 2.7647e-06),
    3: (-98.9519, -0.032107, -0.0031921, -0.00053193, 0.00034538, 3.9712e-05, -3.3786e-05, -2.4431e-05, -1.8777e-05, 1.1693e-05),
    4: (-99.0, 0.041432, 0.0071278, 0.00062904, 0.0006978, 8.1901e-07, 1.5243e-05, -1.5509e-05, -1.1703e-05, -9.1052e-06),
    5: (-83.904, 0.034067, 0.0023265, 0.0001752, 0.00016558, 6.6441e-05, -1.4749e-07, 1.9119e-05, -1.6489e-05, 6.1903e-06),
    6: (2.5889, -0.09249, -0.0020789, 0.0003652, 0.00046589, 0.00013205, 5.8575e-05, 8.1639e-06, 2.1329e-06, -4.3283e-07),
    7: (17.6741, -0.14258, 0.0047428, 0.0024954, 0.0016309, 0.00016368, 0.00016115, -6.0616e-06, 2.3445e-05, -5.2195e-06),
    8: (-61.5361, -0.29404, 0.039262, -0.013225, 0.0013857, 0.001546, 0.0021024, 0.00028915, -4.0239e-05, -6.5015e-05),
    9: (-19.6515, -0.38395, 0.10896, -0.038261, 0.0017678, 0.0017367, 0.0009446, -0.0011625, -0.00020122, 5.0495e-05),
    10: (-20.056, -0.70308, 0.10215, 0.083426, -0.0067108, -0.016897, -0.0029131, 0.0030365, 0.0023397, 0.0010361),
    11: (0.0, -0.070402, -0.084221, 0.025029, 0.0048929, 0.0045097, 0.0047099, 0.00032015, -0.00086271, -0.00019294),
    12: (-1.8569, -0.25612, 0.33314, -0.17016, 0.081347, -0.034756, 0.011302, -0.00424, 0.0016786, -0.00050006),
    13: (-17.2035, -1.2719, 0.23411, -0.048701, 0.045734, -0.019475, 0.0054709, -0.0033089, 0.0012664, -0.00053288),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2893, None),  # 1
    (1.3494, 0.6419, 1.55),
    (-99.9831, 0.0609, None),
    (-6.8622, 0.2, 1.68),
    (6.9836, 0.2409, None),  # 5
    (7.9951, 0.2619, 1.62),
    (9.0558, 0.1937, None),
    (16.2161, 0.2033, 1.68),
    (6.0277, 0.2586, None),
    (2.5573, 0.4756, 1.54),  # 10
    (-4.4336, 0.4024, None),
    (-4.1031, 0.33, 1.54),
    (1.7829, 0.1025, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.479, None),  # 15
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
