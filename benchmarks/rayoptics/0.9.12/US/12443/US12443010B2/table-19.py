"""Wide-angle lens, 7 elements, 2.1569 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-120.0, 0.00090719, -1.9002e-05, 7.5092e-07, -2.7227e-08, 6.5158e-10),
    4: (-1.3386, 0.0059715, 0.0003785, 2.2685e-06, 3.3608e-07, 3.0604e-07),
    5: (2.2546, -0.00554, 0.00041069, 1.6756e-05, -2.9208e-06, 1.0887e-06),
    6: (5.4197, -0.0070322, 0.00063452, -3.9466e-05, 5.9219e-06, -1.0475e-07),
    10: (-20.7513, -0.0040939, 0.00030297, -7.4436e-05, 4.6143e-05, -1.0335e-05),
    11: (-1.0, -0.00021695, 0.0018742, -0.0004732, 6.9285e-05, -4.1979e-06),
    12: (-26.3752, -0.0063853, 0.00065068, -3.7999e-05, 3.283e-06, -1.7631e-07),
    13: (-16.8919, -0.0013623, 2.2548e-05, 4.2354e-06, 3.4189e-07, -1.5655e-08),
    14: (0.0, -0.0009435, -5.0312e-05, 5.2635e-06, -5.8811e-07, 3.6735e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.6528, 1.3, 1.78),  # 1
    (5.8229, 3.1638, None),
    (19.88, 0.67, 1.52),
    (2.4565, 3.1552, None),
    (-5.2358, 1.24, 1.54),  # 5
    (-10.2055, 0.1448, None),
    (9.38, 2.6, 1.85),
    (-9.38, -0.1024, None),
    (0.0, 0.2, None),
    (9.7229, 2.52, 1.64),  # 10
    (1.2856, 3.17, 1.54),
    (-8.582, 0.2721, None),
    (9.3, 2.0, 1.54),
    (-10.2313, 1.0026, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 1.9962, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.2, None),  # 18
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
