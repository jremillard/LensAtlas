"""Miniature camera lens, 7 elements, 1.72 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.4844, -0.0058896, 0.0001323, 1.1882e-05, -1.2394e-06, -3.565e-08),
    2: (-0.3588, 0.012699, 0.00026138, 0.0026185, -0.00052076, 2.1724e-05),
    3: (-0.2424, -0.0051891, -0.0090681, -0.0016555, -0.003031, 0.0),
    4: (99.0, -0.018042, -0.023189, -0.0017803, 0.0017471, 0.0),
    5: (80.9353, -0.017769, -0.03667, -0.021403, 0.0086515, 0.0),
    6: (99.0, 0.013026, -0.020266, -0.026184, 0.00052012, 0.0),
    8: (0.0744, 0.00094389, 0.0043339, -0.0063072, 0.0043899, 0.0),
    9: (2.8487, -0.033076, 0.019887, 0.023747, -0.0065654, 0.0),
    10: (3.104, -0.023377, 0.020744, 0.019506, -0.0040279, 0.0),
    11: (-99.0, 0.031465, 0.022399, 0.0057373, 0.00043603, 0.0),
    12: (7.2271, -0.021073, -0.0044208, 0.0014531, -1.9112e-05, 0.0),
    13: (5.0365, -0.027336, 0.0048699, -0.00016695, -0.0014181, 0.0),
    14: (0.4952, -0.033576, 0.00044795, 0.0010971, -5.4839e-05, 0.0),
    15: (52.5878, -0.032906, 0.0056333, -0.00011128, -3.8457e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.3155, 0.23, 1.54),  # 1
    (1.3964, 2.4864, None),
    (3.7278, 0.4298, 1.55),
    (-13.6129, 0.2156, None),
    (-9.6748, 0.2372, 1.67),  # 5
    (556.9517, 0.0507, None),
    (0.0, 0.03, None),
    (2.0327, 0.6813, 1.55),
    (-3.2757, 0.5925, None),
    (-2.8045, 0.23, 1.67),  # 10
    (-9.1087, 0.0368, None),
    (4.3099, 0.7224, 1.54),
    (-3.7302, 0.7123, None),
    (-1.6867, 0.23, 1.67),
    (-14.0988, 0.315, None),  # 15
    (0.0, 0.0, None),
    (0.0, 0.3, None),  # 17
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
