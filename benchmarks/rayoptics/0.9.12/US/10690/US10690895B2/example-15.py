"""US10690895B2/example-15: zoom lens, 16 elements, 12.394 to 98.395 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d21, d24, d27
    1: (12.394, 4.08, 0.6, 54.446, 1.804, 19.374, 27.235),
    2: (34.614, 4.08, 15.33, 12.902, 11.287, 10.356, 26.77),
    3: (98.395, 4.08, 54.232, 2.101, 17.737, 9.012, 21.664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.3145e-05, -6.5845e-08, 1.4733e-10, -1.2121e-13),
    7: (0.0867, 6.5478e-06, -2.4918e-08, -4.0563e-10, 2.45e-13),
    14: (0.0, 9.3433e-07, 2.6679e-07, 1.9714e-09, 0.0),
    15: (0.0, 6.59e-05, 3.3926e-07, 2.5984e-09, 0.0),
    21: (0.0, 1.1164e-06, -2.8877e-08, 2.0108e-10, 0.0),
    24: (0.7014, -3.684e-05, -1.7126e-07, -1.6182e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d21, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.723, 2.2, (1.85478, 24.8)),  # 1
        (65.506, 6.652, (1.497, 81.54)),
        (902.604, 0.15, None),
        (78.718, 4.955, (1.6516, 58.55)),
        (315.968, d5, None),  # 5
        (650.849, 1.8, (1.8061, 40.92)),
        (16.021, 9.118, None),
        (-44.184, 1.2, (1.497, 81.54)),
        (21.518, 5.812, (1.92119, 23.96)),
        (-626.313, 0.913, None),  # 10
        (-70.937, 1.2, (2.00069, 25.46)),
        (164.529, d12, None),
        (0.0, 0.978, None),  # 13: stop
        (24.562, 3.334, (1.58313, 59.38)),
        (-49.96, 0.769, None),  # 15
        (-91.78, 1.0, (1.883, 40.76)),
        (41.364, 3.116, (1.497, 81.54)),
        (-41.479, 1.128, None),
        (69.211, 1.0, (2.001, 29.13)),
        (33.816, 5.038, (1.497, 81.54)),  # 20
        (-17.742, d21, None),
        (-387.298, 2.322, (1.75211, 25.05)),
        (-16.503, 1.0, (1.7432, 49.34)),
        (15.857, d24, None),
        (36.916, 8.589, (1.497, 81.54)),  # 25
        (-19.371, 1.4, (1.92286, 20.88)),
        (-28.706, d27, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
