"""US11300764B2/example-11: zoom lens, 16 elements, 16.497 to 77.751 mm, f/4.12 to 4.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.497, 4.12, 0.8, 20.01, 2.4, 4.01),
    2: (36.533, 4.12, 16.301, 6.315, 3.974, 15.227),
    3: (77.751, 4.13, 36.16, 0.948, 2.502, 30.211),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -2.8490089e-05, 3.4001978e-06, 8.6025369e-08, -1.5881372e-08, 4.6954316e-11, 2.5563829e-11, -2.8828379e-13),
    7: (0.0, -7.0282771e-05, 5.3460017e-06, -3.5251621e-08, -6.1941991e-08, 6.3478737e-09, 4.1329015e-11, -2.5970681e-11),
    15: (0.0, -2.602637e-05, 8.9327675e-06, -2.0288251e-06, 1.4984851e-07, 8.9124018e-09, -1.6175571e-09, 3.8219433e-11),
    16: (0.0, -5.251972e-06, 1.1905465e-05, -2.8991687e-06, 2.520633e-07, 1.1490979e-08, -3.0037271e-09, 1.0930036e-10),
    20: (0.0, -5.1646523e-05, -1.3212713e-05, 9.0512974e-06, -2.6426652e-06, 3.9970349e-07, -3.0895564e-08, 9.5538736e-10),
    21: (0.0, 3.0888509e-05, -1.1362506e-05, 7.4686715e-06, -2.0164295e-06, 2.7982876e-07, -1.9958501e-08, 5.7836273e-10),
    28: (0.0, 2.2349857e-05, 5.5598856e-06, -8.5821407e-07, 1.4544149e-08, 3.8678891e-09, -1.9921474e-10, -3.5162202e-14),
    29: (0.0, 4.5879069e-05, -1.7722904e-06, 2.7031166e-07, -3.9980318e-08, 4.4104943e-10, 2.3673571e-10, -1.1877867e-11),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (128.24623, 1.5, (1.84666, 23.78)),  # 1
        (66.354, 5.42, (1.72916, 54.67)),
        (370.23098, 0.15, None),
        (60.85319, 4.91, (1.6968, 55.53)),
        (218.25042, d5, None),  # 5
        (294.10562, 2.0, (1.8078, 40.89)),
        (13.29231, 8.38, None),
        (-17.12196, 0.7, (1.618, 63.39)),
        (-108.18599, 0.15, None),
        (89.95607, 3.62, (1.92287, 20.88)),  # 10
        (-33.23372, 1.45, None),
        (-19.01017, 0.7, (1.84667, 23.79)),
        (-27.63008, d13, None),
        (0.0, 1.1, None),  # 14: stop
        (16.62717, 4.51, (1.68893, 31.16)),  # 15
        (-416.39974, 1.64, None),
        (50.66171, 0.7, (1.84667, 23.79)),
        (10.881, 3.75, (1.618, 63.39)),
        (19.23257, 1.6, None),
        (16.53927, 5.89, (1.4971, 81.56)),  # 20
        (-20.80043, d21, None),
        (87.208, 2.0, (1.85896, 22.73)),
        (-87.208, 0.61, (1.8044, 39.59)),
        (20.15648, d24, None),
        (398.56925, 3.3, (1.5168, 64.2)),  # 25
        (-46.616, 1.2, (1.6935, 53.35)),
        (0.0, 0.511, None),
        (-83.44813, 3.69, (1.58313, 59.46)),
        (-29.56019, 14.614, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
