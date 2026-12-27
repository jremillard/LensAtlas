"""US9134512B2/embodiment-4: zoom lens, 18 elements, 18.54 to 194.16 mm, f/3.22 to 5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d17, d20, d27, d30
    1: (18.54, 3.22, 1.0, 23.28, 2.0, 15.82, 2.15, 36.33),
    2: (49.15, 4.22, 27.02, 12.13, 7.55, 8.52, 2.44, 48.94),
    3: (194.16, 5.66, 53.04, 0.99, 13.09, 1.23, 1.0, 63.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (-1.0, 6.14631e-06, 3.62393e-09, -7.35936e-11),
    21: (-1.0, -1.05962e-05, -1.59212e-09, 2.34394e-11),
}  # fmt: skip


def rows(d5, d13, d17, d20, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.956, 2.0, (1.8061, 33.3)),  # 1
        (57.843, 9.2, (1.497, 81.5)),
        (-395.223, 0.1, None),
        (53.823, 5.6, (1.497, 81.5)),
        (259.317, d5, None),  # 5
        (55.974, 1.2, (1.883, 40.8)),
        (19.148, 4.7, None),
        (-72.361, 1.2, (1.7725, 49.6)),
        (25.866, 3.2, (1.68893, 31.1)),
        (-239.696, 1.9, None),  # 10
        (-33.205, 1.0, (1.83481, 42.7)),
        (24.506, 2.5, (1.84666, 23.9)),
        (-136.787, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (28.747, 3.2, (1.713, 53.9)),  # 15
        (-21.749, 1.0, (1.85026, 32.3)),
        (-109.187, d17, None),
        (-40.784, 1.13, (1.6516, 58.5)),
        (32.12, 2.25, (1.85026, 32.3)),
        (101.352, d20, None),  # 20
        (136.686, 3.6, (1.603, 65.4)),
        (-27.798, 0.1, None),
        (45.798, 4.7, (1.497, 81.5)),
        (-24.721, 1.0, (1.8061, 33.3)),
        (340.461, 0.1, None),  # 25
        (50.0, 3.5, (1.603, 65.4)),
        (-51.026, d27, None),
        (103.719, 2.0, (1.80809, 22.8)),
        (-109.878, 1.1, (1.83481, 42.7)),
        (28.098, d30, None),  # 30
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
