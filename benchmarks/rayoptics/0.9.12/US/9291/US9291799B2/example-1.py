"""US9291799B2/example-1: zoom lens, 9 elements, 3.4 to 9.69 mm, f/2.4 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.4, 2.4, 7.11, 1.71, 1.3),
    2: (5.75, 3.44, 4.11, 1.0, 5.01),
    3: (9.69, 4.65, 0.76, 1.9, 7.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.274, -1.99537e-03, -2.58039e-05, -9.39645e-06),
    8: (-2.228, 4.53625e-03, -8.1328e-05, 6.82728e-06),
    9: (4.423, 1.67943e-03, -7.88648e-05, -2.62814e-06),
    14: (-4.001, 1.10666e-03, 1.80226e-04, 7.82646e-05),
    16: (0.0, 4.61411e-03, -1.41368e-04, -1.27075e-04),
    17: (0.0, 7.23481e-03, -3.46512e-04, -1.21948e-04),
    19: (0.0, -1.53947e-03, -2.068e-05, 0.0),
    20: (0.0, 5e-04, -4.88652e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.72903, 54.04)),  # 1
        (3.273, 1.18, None),
        (0.0, 4.65, (1.883, 40.8)),
        (0.0, 0.21, None),
        (9.122, 0.8, (1.94595, 17.98)),  # 5
        (14.157, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (3.742, 1.8, (1.55332, 71.68)),
        (-16.985, 0.32, None),
        (10.438, 1.27, (1.497, 81.54)),  # 10
        (-5.421, 0.4, (1.91082, 35.25)),
        (6.392, 0.4, None),
        (7.697, 1.0, (1.53367, 55.82)),
        (-5.586, d14, None),
        (-19.471, 1.0, (1.53367, 55.82)),  # 15
        (-3.371, 0.31, None),
        (-2.859, 0.4, (1.53367, 55.82)),
        (7.386, d18, None),
        (9.352, 0.83, (1.63493, 23.9)),
        (-20.773, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
