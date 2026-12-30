"""Miniature camera lens, 7 elements, 2.462 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-14.368, -0.0087674, 4.9395e-05, -0.0001107, 0.00012595, -6.8522e-05, 1.9972e-05, -3.3169e-06, 2.9463e-07, -1.0613e-08),
    4: (-5.4743, -0.0056076, -0.00011468, 0.00028458, -0.00014172, 4.1304e-05, -7.5662e-06, 8.7881e-07, -6.0835e-08, 2.0491e-09),
    5: (2.3313, 0.015058, -0.0026072, 0.0021296, -0.0094009, 0.015241, -0.011454, 0.0026601, 0.0, 0.0),
    6: (-3.9626, 0.014232, 0.041264, -0.10353, 0.11903, -0.07264, 0.020498, -0.0021539, 0.0, 0.0),
    7: (-6.8695, -0.050293, 0.084119, -0.16019, 0.18984, -0.13717, 0.053935, -0.0091848, -0.00012168, 0.0001592),
    8: (-2.2679, -0.039735, 0.069424, -0.074965, 0.071093, -0.04665, 0.021545, -0.0064422, 0.0010712, -7.3743e-05),
    9: (12.831, 0.035965, -0.0063593, 0.025532, -0.03987, 0.028337, -0.010927, 0.0023395, -0.00026195, 1.1992e-05),
    10: (28.151, 0.01375, 0.022617, -0.0013812, -0.017365, 0.013763, -0.0050813, 0.0010162, -0.00010583, 4.4891e-06),
    11: (8.0647, -0.028673, 0.039246, -0.024305, 0.0083689, -0.0016782, 0.0001881, -9.647e-06, 3.4236e-09, 1.2832e-08),
    12: (-6.0178, -0.025359, 0.017452, -0.0034896, 0.00032504, -1.7708e-05, 1.3153e-06, -1.2942e-07, 6.5168e-09, -1.1535e-10),
    13: (59.972, -0.13252, 0.067549, -0.020566, 0.0041, -0.00053224, 4.4225e-05, -2.2589e-06, 6.4354e-08, -7.8033e-10),
    14: (-20.838, -0.063002, 0.026626, -0.0072925, 0.0013201, -0.0001598, 1.2703e-05, -6.2767e-07, 1.7272e-08, -2.0069e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.064, 0.8, 1.778),  # 1
    (2.761, 2.691, None),
    (-8.688, 1.62, 2.03),
    (-4.497, 1.558, None),
    (2.92, 0.552, 1.5357),  # 5
    (-4.033, 0.067, None),
    (4.176, 0.36, 1.661),
    (2.216, 0.794, None),
    (-5.815, 0.35, 1.661),
    (-14.583, 0.053, None),  # 10
    (15.09, 1.454, 1.5444),
    (-4.024, 0.5, None),
    (34.135, 0.46, 1.661),
    (3.282, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.525, None),  # 16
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
