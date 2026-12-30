"""Wide-angle lens, 9 elements, 5.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.4466, 0.01407, -0.0043374, 0.00094785, -0.0016202, 0.0009319, -0.0002458),
    2: (-71.414, 0.00034997, -0.0082737, 0.0062993, -0.0027539, 0.00075721, -0.00020111),
    3: (-8.2761, 0.0010148, -0.0068501, 0.0079525, -0.0031563, 0.0016064, -0.00037294),
    4: (10.6985, 0.0014101, -0.014925, 0.0073687, -0.0040137, 0.0033457, -0.00077799),
    5: (-17.3402, -0.023529, 0.003374, -0.011003, 0.0086892, -0.0019192, 3.8846e-05),
    6: (-6.6504, -0.019468, 0.012381, -0.011121, 0.0080579, -0.0025993, 0.00029048),
    7: (-6.6855, -0.0071233, 0.0027999, -0.0013367, 0.00046551, -0.00010082, 7.6002e-06),
    8: (-90.0, -0.014563, 0.0021601, -0.00098642, -7.7051e-05, 9.7663e-05, -1.8637e-05),
    9: (-25.7367, -0.01465, -0.0031613, 0.0039357, -0.0021165, 0.00045506, -3.5093e-05),
    10: (90.0, -0.039395, 0.014697, -0.0072685, 0.0018269, -0.0002649, 1.9848e-05),
    11: (-1.5578, 0.036892, -0.01465, 0.0020447, 3.3723e-05, -2.9513e-05, 1.4415e-06),
    12: (-3.3632, 0.022377, -0.016715, 0.0063915, -0.0014101, 0.00016857, -8.039e-06),
    13: (-0.8327, -0.027855, 0.0028448, -0.00034336, 1.2179e-05, -2.9177e-06, 1.7656e-07),
    14: (-75.5688, 0.01529, -0.010452, 0.0026446, -0.00041507, 3.5924e-05, -1.2685e-06),
    15: (0.9346, -0.0041612, -7.7518e-05, 0.00019032, -3.4759e-05, 2.7748e-06, -7.9753e-08),
    16: (-6.4139, 0.003078, -0.001719, 0.001029, -0.00020812, 1.6779e-05, -4.7824e-07),
    17: (47.2073, -0.032764, -0.0025028, 0.0016046, -0.00022723, 1.5278e-05, -4.1308e-07),
    18: (-5.5496, -0.020309, 0.0027704, -0.00022897, 1.1234e-05, -3.1568e-07, 3.7792e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.4377, 0.3786, 1.54),  # 1
    (8.4107, 0.1, None),
    (7.373, 0.2532, 1.54),
    (9.5719, 0.1154, None),
    (5.6774, 0.2, 1.64),  # 5
    (4.0208, 0.3758, None),
    (7.9872, 0.6569, 1.54),
    (16.3434, 0.3289, None),
    (8.2151, 0.6516, 1.54),
    (-32.276, 0.1, None),  # 10
    (-3.2237, 0.2, 1.64),
    (-6.8594, 0.2379, None),
    (2.811, 0.5877, 1.54),
    (9.8085, 0.6029, None),
    (-6.724, 0.3507, 1.54),  # 15
    (-2.486, 0.757, None),
    (-27.7391, 0.35, 1.54),
    (1.9032, 0.4534, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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
