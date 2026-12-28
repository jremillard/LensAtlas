"""US6061180A/example-1: zoom lens, 16 elements, 28.89 to 131.14 mm, f/3.6 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d17, d20, d23, d29
    1: (28.89, 3.6, 2, 11.4, 8.9, 0.8, 1.8, 12.5, 40.0657),
    2: (50, None, 13.78, 6.97, 6.29, 3.41, 3.74, 7.95, 48.0326),
    3: (131.14, 5.75, 33.5, 1.4, 2.34, 7.36, 5.9, 1.84, 55.9337),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    27: (0.0, 1.29656e-05, 1.07517e-08, -3.30087e-11, 8.80605e-14),
}  # fmt: skip


def rows(d5, d13, d14, d17, d20, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.994, 2.0, (1.84666, 23.8)),  # 1
        (53.844, 8.0, (1.6968, 55.5)),
        (459.765, 0.2, None),
        (47.062, 6.2, (1.713, 53.8)),
        (123.091, d5, None),  # 5
        (96.212, 1.2, (1.83481, 42.7)),
        (14.259, 5.8, None),
        (-68.032, 1.1, (1.804, 46.6)),
        (52.671, 0.2, None),
        (24.884, 4.6, (1.84666, 23.8)),  # 10
        (-49.424, 0.3, None),
        (-38.098, 1.1, (1.83481, 42.7)),
        (67.11, d13, None),
        (0.0, d14, None),  # 14: stop
        (26.756, 1.0, (1.84666, 23.8)),  # 15
        (15.78, 5.0, (1.60311, 60.7)),
        (-39.386, d17, None),
        (28.082, 3.9, (1.51742, 52.4)),
        (-28.52, 1.0, (1.83481, 42.7)),
        (1182.852, d20, None),  # 20
        (-51.345, 3.2, (1.80518, 25.4)),
        (-15.219, 1.0, (1.70154, 41.2)),
        (50.487, d23, None),
        (101.396, 3.5, (1.72342, 38)),
        (-118.885, 0.2, None),  # 25
        (57.922, 7.8, (1.58313, 59.4)),
        (-23.956, 2.0, None),
        (-25.378, 1.8, (1.84666, 23.8)),
        (-197.498, d29, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
