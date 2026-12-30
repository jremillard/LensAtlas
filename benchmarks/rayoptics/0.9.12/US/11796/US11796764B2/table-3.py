"""Camera lens, 7 elements, 51.065 mm, f/4.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-0.68799, 9.627e-06, -1.7468e-08, -1.652e-10, -1.688e-12, -5.2923e-14, 1.0439e-16, -2.8467e-18, -7.0831e-20, -6.9794e-22),
    6: (-2.2876, 2.7802e-05, -7.5743e-08, -6.5689e-10, -7.3886e-12, -8.09e-14, -1.4484e-15, -1.116e-17, -7.4169e-20, 2.4791e-21),
    7: (0.0, -5.4103e-05, 4.9106e-07, -1.029e-09, -6.8884e-12, -2.0355e-13, -1.7165e-15, -7.3942e-18, 7.8341e-20, 5.5891e-21),
    8: (0.074584, -0.00011985, 1.1151e-07, -4.66e-09, 9.5882e-11, -5.5095e-13, -1.2476e-14, 9.7509e-18, 2.0635e-19, -2.8543e-20),
    9: (0.057621, -0.00010236, 7.8608e-07, -3.2835e-09, -3.6256e-11, 1.0988e-12, 1.0762e-15, -1.4803e-16, -1.4338e-17, 2.5985e-19),
    10: (-3.4563, -0.00011099, 1.2701e-06, -1.0214e-08, -1.7372e-12, -1.2184e-12, -9.8283e-14, -2.1098e-15, -1.0978e-17, -7.756e-19),
    11: (3.2996, -9.7802e-05, -2.4226e-07, 1.5121e-08, -4.4001e-10, -8.28e-13, -1.5038e-13, -2.6748e-15, 3.9932e-18, 9.5909e-19),
    12: (-0.091303, -0.00022065, 1.4331e-06, 4.7237e-08, 7.8577e-10, -4.498e-11, 4.8752e-14, 8.6133e-15, 2.4805e-16, 2.3507e-18),
    13: (-0.79544, -0.00019865, 7.7968e-07, 3.0609e-08, 3.6042e-10, 1.3433e-12, -1.9917e-13, -1.2735e-14, -2.841e-16, -1.2624e-17),
    14: (1.037, -0.00013835, -6.9113e-07, 2.3485e-09, 5.4307e-11, -6.8154e-12, -8.8829e-13, 1.5709e-15, 9.4151e-17, 1.2443e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 6.0, 1.723),
    (0.0, 6.0, 1.723),
    (0.0, 2.35, None),
    (15.241, 5.931, 1.537),  # 5
    (-38.195, 0.107, None),
    (-275.86, 3.171, 1.621),
    (12.034, 3.575, None),
    (13.354, 3.565, 1.679),
    (47.598, 0.196, None),  # 10
    (39.104, 1.215, 1.621),
    (9.411, 2.004, None),
    (27.689, 1.387, 1.547),
    (-93.536, 12.377, None),
    (0.0, 0.0, None),  # 15
    (0.0, 6.0, None),
    (0.0, 6.0, None),
    (0.0, 1.0, None),
    (0.0, 0.21, 1.519),
    (0.0, 4.807, None),  # 20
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
