"""US8203799B2/example-6: zoom lens, 7 elements, 3.203 to 9.596 mm, f/2.8 to 5.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d3, d8, d10
    1: (3.20257, 2.8, 5.19993, 0.70568, 1.74309),
    2: (5.53312, 3.7911, 2.0916, 3.1974, 1.41071),
    3: (9.59604, 5.5507, 0.31355, 6.50579, 0.80321),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.9252, 4.8716e-04, 2.6521e-04, -7.1478e-06),
    2: (-0.2103, 5.002e-03, -2.4714e-03, 3.4076e-04),
    3: (-0.0579, -1.093e-03, -2.9466e-04, 1.1953e-04),
    5: (-1.8881, 3.7799e-02, 1.8373e-03, 0.0),
    7: (-0.3998, -6.0162e-03, 2.8044e-02, -2.4492e-02),
    8: (2.1715, 4.9777e-02, -7.5507e-04, 1.1901e-02),
    10: (-4.7623, -2.2119e-02, 3.2295e-03, -2.3192e-04),
    11: (-1.4721, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-9.9751, 0.5, (1.53071, 55.69)),  # 1
        (6.5289, 0.25, (1.7629, 15.8)),
        (8.2211, d3, None),
        (0.0, -0.2158, None),  # 4: stop
        (1.8751, 1.0, (1.53071, 55.69)),  # 5
        (10.1366, 0.1, (1.7629, 15.8)),
        (4.8643, 0.5, (1.53071, 55.69)),
        (6.702, d8, None),
        (-17.4168, 0.9, (1.53071, 55.69)),
        (-2.4719, d10, None),  # 10
        (-2.4149, 0.4, (1.53071, 55.69)),
        (1263.6385, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.31705, None),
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
