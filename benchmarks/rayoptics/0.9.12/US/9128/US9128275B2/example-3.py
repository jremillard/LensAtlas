"""US9128275B2/example-3: zoom lens, 9 elements, 6.09 to 17.8 mm, f/1.45 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d18
    1: (6.09, 1.45, 20.85, 8.55, 1.0),
    2: (12.19, 1.9, 4.91, 4.36, 5.19),
    3: (17.8, 2.44, 2.43, 0.5, 9.05),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    10: (-0.16863, 1.38442e-04, -3.64273e-04, 2.14069e-04, -1.07462e-04, 1.84832e-05, 2.90869e-06, -2.18967e-06, 5.64154e-07, -7.38077e-08, -1.62232e-09, 1.71311e-09, -8.19774e-11, -1.94415e-11, 1.68518e-12),
    11: (3.46706, 1.40655e-04, 1.29995e-04, 1.95984e-05, 2.9702e-05, -3.21623e-05, 7.68826e-06, 7.36761e-07, -4.50691e-07, 1.23593e-08, 6.97463e-09, 6.01839e-10, -2.25918e-10, 2.34512e-12, 1.16817e-12),
}  # fmt: skip


def rows(d8, d9, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.5819, 6.12, (1.7725, 49.6)),  # 1
        (258.4465, 1.79, None),
        (-385.0637, 1.05, (1.51742, 52.43)),
        (8.6965, 5.74, None),
        (-22.3123, 0.86, (1.5927, 35.31)),  # 5
        (22.3123, 0.77, None),
        (17.9934, 2.8, (1.95906, 17.47)),
        (36.0751, d8, None),
        (0.0, d9, None),  # 9: stop
        (8.6892, 5.15, (1.56867, 58.27)),  # 10
        (-19.8167, 0.15, None),
        (75.2262, 0.8, (1.738, 32.26)),
        (7.632, 3.7, (1.497, 81.54)),
        (-21.8661, 0.62, None),
        (-50.5326, 1.01, (1.738, 32.26)),  # 15
        (7.0025, 0.58, None),
        (8.6989, 2.95, (1.90366, 31.32)),
        (-167.1435, d18, None),
        (0.0, 1.5, (1.51633, 64.14)),
        (0.0, 6.31, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
