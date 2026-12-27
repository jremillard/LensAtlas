"""US10830992B2/example-5: zoom lens, 17 elements, 18.558 to 194.361 mm, f/3.61 to 6.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d23, d26, d28, d30
    1: (18.558, 3.61, 0.8, 23.274, 1.471, 3.533, 1.563, 19.216),
    2: (68.429, 5.74, 24.719, 3.764, 8.416, 10.983, 8.603, 20.37),
    3: (194.361, 6.49, 57.136, 1.426, 1.809, 17.232, 15.094, 30.324),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, -2.4276014e-20, 1.5475841e-05, -3.3812045e-07, -2.0599396e-08, 5.6685427e-09, -4.4293362e-10, 3.653736e-12, 6.0644102e-13),
    15: (0.0, -4.3368087e-20, 2.0837324e-05, -1.9902782e-06, -2.8749911e-07, 1.3036548e-07, -5.8373906e-09, -7.3377011e-10, 1.2198849e-11),
    16: (0.0, 0.0, 6.8845365e-05, -3.6824306e-06, 3.6192735e-07, 8.8192414e-08, -7.5020753e-09, -5.1711433e-10, 8.0889195e-12),
    22: (0.0, 1.3877788e-18, -4.0743079e-05, -1.6352409e-05, 9.9720128e-06, -2.6703164e-06, 3.8909131e-07, -3.032171e-08, 9.8325654e-10),
    23: (0.0, 1.3877788e-18, 3.152952e-05, -7.8595749e-06, 5.82332e-06, -1.7176068e-06, 2.712079e-07, -2.2614184e-08, 7.8431226e-10),
    27: (0.0, 0.0, -2.3107642e-04, 2.163336e-05, 2.3121322e-06, -4.6603486e-07, -5.4648501e-09, 2.1319079e-09, -1.9106189e-11),
    28: (0.0, 0.0, -2.1034145e-04, 1.7578744e-05, 2.2445862e-06, -4.0212625e-07, -6.1941686e-09, 2.2341188e-09, -4.351971e-11),
}  # fmt: skip


def rows(d5, d13, d23, d26, d28, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.71081, 1.5, (1.738, 32.33)),  # 1
        (53.55987, 7.418, (1.497, 81.61)),
        (1450.19213, 0.15, None),
        (57.75495, 5.173, (1.497, 81.61)),
        (220.51162, d5, None),  # 5
        (66.03826, 0.3, (1.51876, 54.04)),
        (56.39697, 1.2, (1.834, 37.21)),
        (13.47361, 8.109, None),
        (-21.76017, 0.71, (1.51742, 52.43)),
        (21.70418, 4.382, (1.84666, 23.78)),  # 10
        (-70.75984, 1.698, None),
        (-20.07004, 0.7, (1.83481, 42.74)),
        (-38.1774, d13, None),
        (0.0, 0.8, None),  # 14: stop
        (17.2964, 3.0, (1.68948, 31.02)),  # 15
        (166.67583, 0.15, None),
        (20.98487, 4.591, (1.48749, 70.24)),
        (-25.06299, 0.15, None),
        (-81.19765, 0.6, (1.85025, 30.05)),
        (10.48395, 3.308, (1.48749, 70.24)),  # 20
        (21.62271, 2.0, None),
        (15.86412, 4.901, (1.497, 81.61)),
        (-23.6794, d23, None),
        (53.83432, 2.047, (1.80809, 22.76)),
        (-68.74251, 0.6, (1.83481, 42.74)),  # 25
        (16.15453, d26, None),
        (-57.53685, 1.0, (1.53409, 55.87)),
        (-2502.20531, d28, None),
        (-87.97978, 3.832, (1.48749, 70.24)),
        (-25.3477, d30, None),  # 30
        (0.0, 2.85, (1.54763, 54.99)),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
