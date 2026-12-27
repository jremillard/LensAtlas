"""US10126523B2/embodiment-4: zoom lens, 11 elements, 4.11 to 19.41 mm, f/3.63 to 6.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d19, d22
    1: (4.11, 3.63, 0.3, 4.39, 4.97, 2.88, 1.53),
    2: (9.09, 4.95, 3.09, 2.18, 2.22, 2.58, 4.0),
    3: (19.41, 6.42, 5.89, 0.3, 0.08, 1.35, 6.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.65364e-04, -1.8904e-05, 8.5768e-07),
    6: (0.0, 3.25584e-04, 0.0, 0.0),
    7: (0.0, 7.91545e-04, 0.0, 0.0),
    8: (0.0, -1.06421e-03, -1.65978e-04, 3.57188e-05),
    12: (0.0, -5.99235e-04, -6.37234e-05, 6.42978e-06),
    15: (0.0, -2.25397e-04, 1.50714e-05, -5.0185e-07),
    22: (0.0, 6.11527e-04, 6.28369e-05, -3.97754e-06),
}  # fmt: skip


def rows(d6, d11, d14, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.388, 0.3, (2.00069, 25.5)),  # 1
        (5.762, 0.9, None),
        (0.0, 5.0, (2.001, 29.1)),
        (0.0, 0.1, None),
        (7.127, 1.8, (1.62263, 58.2)),  # 5
        (-8.2, d6, None),
        (-7.049, 0.3, (1.85135, 40.1)),
        (6.645, 0.28, None),
        (-58.253, 0.3, (1.883, 40.8)),
        (6.064, 1.0, (1.89286, 20.4)),  # 10
        (-31.609, d11, None),
        (8.526, 0.8, (1.4971, 81.6)),
        (896.594, 0.0, None),
        (0.0, d14, None),  # 14: stop
        (9.863, 2.1, (1.55332, 71.7)),  # 15
        (-13.251, 2.58, None),
        (11.427, 2.3, (1.497, 81.5)),
        (-5.084, 0.3, (2.00272, 19.3)),
        (-9.999, d19, None),
        (-16.745, 1.7, (1.76182, 26.5)),  # 20
        (-4.301, 0.3, (1.85135, 40.1)),
        (17.954, d22, None),
        (0.0, 0.25, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
