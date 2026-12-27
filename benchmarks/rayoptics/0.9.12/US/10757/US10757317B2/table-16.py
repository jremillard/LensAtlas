"""US10757317B2/table-16: zoom lens, 33 elements, 21.325 to 940.421 mm, f/3.63 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (21.325, 3.63, 3.654, 291.03, 2.632, 3.068),
    2: (940.421, 5.6, 180.163, 2.597, 4.896, 112.728),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (5.1978006, -1.4915264e-07, 6.4838119e-11, -1.4755986e-13, -1.2425766e-15, 9.0090698e-18, -2.4637037e-20, 3.3954656e-23, -2.3518743e-26, 6.5195965e-30),
    22: (-0.00188165, 5.2908271e-08, -1.2361048e-11, 4.2840858e-14, 2.6115764e-16, -1.0578007e-18, 1.7610551e-21, -1.5478807e-24, 7.0299898e-28, -1.2960971e-31),
    26: (-0.17680741, -4.050961e-07, -2.9429045e-11, 7.2124987e-14, 5.311405e-17, -3.8104872e-19, 5.5044486e-22, -3.3967503e-25, 7.5129586e-29, 2.3843345e-33),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 63: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (955.81543, 4.4, (1.834, 37.21)),  # 1
        (302.2587, 3.644, None),
        (297.42207, 23.792, (1.43387, 95.18)),
        (-722.93744, 22.015, None),
        (296.36518, 14.584, (1.43387, 95.18)),  # 5
        (0.0, 0.12, None),
        (476.1692, 12.551, (1.43387, 95.18)),
        (0.0, 2.75, None),
        (171.21493, 11.514, (1.43875, 94.94)),
        (322.66349, d10, None),  # 10
        (1060.94223, 2.0, (2.00069, 25.46)),
        (64.68717, 8.453, None),
        (-163.08241, 1.5, (1.788, 47.37)),
        (118.42396, 6.286, None),
        (-103.99855, 1.512, (1.734, 51.47)),  # 15
        (129.96228, 4.079, (1.89286, 20.36)),
        (1710.87635, 0.12, None),
        (181.47743, 10.158, (1.80518, 25.42)),
        (-56.50189, 1.61, (1.804, 46.53)),
        (-477.82923, d20, None),  # 20
        (212.18454, 6.985, (1.437, 95.1)),
        (-213.88627, d22, None),
        (122.76002, 8.725, (1.437, 95.1)),
        (-213.35733, 1.885, (1.5927, 35.31)),
        (431.03082, 14.389, None),  # 25
        (181.89382, 6.303, (1.437, 95.1)),
        (-418.50132, 0.179, None),
        (620.24327, 1.875, (1.84666, 23.78)),
        (276.42951, 8.433, (1.437, 95.1)),
        (-118.94996, d30, None),  # 30
        (0.0, 4.338, None),  # 31: stop
        (-472.78842, 0.875, (1.59522, 67.73)),
        (37.79609, 0.12, None),
        (37.07247, 3.277, (1.84139, 24.56)),
        (69.41856, 4.015, None),  # 35
        (-82.56395, 0.875, (1.56732, 42.82)),
        (905.88105, 7.15, None),
        (80.28483, 4.635, (1.804, 46.53)),
        (-116.05269, 1.954, (1.80518, 25.42)),
        (9658.72372, 3.742, None),  # 40
        (-176.47308, 3.029, (1.78472, 25.68)),
        (51.37453, 6.51, (1.56883, 56.04)),
        (-58.00579, 1.643, None),
        (306.27765, 5.32, (1.84666, 23.78)),
        (-37.4621, 1.01, (1.6968, 55.53)),  # 45
        (92.43885, 5.306, None),
        (-36.66957, 1.0, (1.816, 46.62)),
        (-70.51093, 16.458, None),
        (562.41538, 19.985, (1.56883, 56.36)),
        (-92.64291, 1.19, None),  # 50
        (88.31713, 11.717, (1.56883, 56.36)),
        (-56.75558, 0.875, (1.91082, 35.25)),
        (101.81604, 0.976, None),
        (91.40555, 5.878, (1.43875, 94.66)),
        (-54.68374, 0.969, None),  # 55
        (152.37116, 5.561, (1.6727, 32.1)),
        (-44.6898, 0.875, (1.90366, 31.31)),
        (1213.00724, 0.25, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 0.0, None),  # 60
        (0.0, 63.0, (1.60863, 46.6)),
        (0.0, 8.5, (1.51633, 64.14)),
        (0.0, 31.202, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
