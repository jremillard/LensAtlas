"""US7957070B2/embodiment-6: zoom lens, 6 elements, 5.1 to 21.93 mm, f/2.59 to 5.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.1, 2.59, 16.63, 4.6, 2.999),
    2: (10.58, 3.64, 5.672, 10.211, 3.109),
    3: (21.93, 5.96, 0.88, 22.308, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20.0, -5.77098e-04, 2.16778e-05, -3.67842e-07, 2.26605e-09),
    2: (-0.630061, -3.61688e-04, -4.54523e-06, 9.54388e-07, -1.9289e-08),
    3: (0.582719, 1.81106e-04, -1.66087e-05, 6.07038e-07, -7.79703e-09),
    6: (0.742552, -1.46402e-03, -7.77951e-05, -1.38619e-06, -1.22583e-06),
    7: (-18.9121, -3.24238e-04, -5.71526e-05, -6.62005e-06, -4.42598e-07),
    10: (0.0, 2.0465e-04, 8.23001e-05, 0.0, 0.0),
    12: (4.10525, 7.18035e-04, -2.0675e-05, 7.96198e-07, -1.05179e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (214.861, 0.856, (1.83441, 37.285)),  # 1
        (6.216, 1.44, None),
        (11.506, 1.676, (2.00178, 19.3)),
        (27.509, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.066, 1.599, (1.6935, 53.201)),
        (-18.57, 0.1, None),
        (20.914, 1.508, (1.8484, 42.337)),
        (-5.878, 0.4, (1.68893, 31.161)),
        (4.322, d10, None),  # 10
        (38.25, 1.614, (1.58313, 59.461)),
        (-14.779, d12, None),
        (0.0, 0.3, (1.5168, 64.198)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.56883, 56.044)),  # 15
        (0.0, 0.6, None),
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
