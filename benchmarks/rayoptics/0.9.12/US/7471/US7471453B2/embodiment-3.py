"""US7471453B2/embodiment-3: zoom lens, 8 elements, 5.81 to 23.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d6, d10, d16, d18, d20; F/4 is assumed, no result depends on it
    1: (5.81, 4.0, 0.7, 20.0, 7.142, 0.998, 1.104693),
    2: (11.61, 4.0, 10.04, 9.212, 7.29, 2.299, 1.066799),
    3: (23.19, 4.0, 15.843, 0.3, 10.899, 1.79, 1.115361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.35e-04, -1.65e-06, -2.82e-08, 3.95e-10),
    8: (0.0, 9.38e-05, -1.74e-06, 9.24e-09, -4e-09),
    14: (0.0, -7.14e-04, 8.27e-07, -6.21e-06, 4.36e-07),
    17: (0.0, -3.47e-05, 1.77e-06, 2.34e-08, 2.22e-10),
}  # fmt: skip


def rows(d6, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.433, 1.0, (1.84666, 23.8)),  # 1
        (13.068, 4.195, None),
        (0.0, 12.0, (1.84666, 23.8)),
        (0.0, 0.3, None),
        (30.525, 3.323, (1.72916, 54.7)),  # 5
        (-28.97, d6, None),
        (-17.932, 0.8, (1.66547, 55.2)),
        (7.149, 0.792, None),
        (8.668, 2.3, (1.84666, 23.8)),
        (17.616, d10, None),  # 10: stop
        (0.0, 1.9, None),
        (7.079, 1.8, (1.72916, 54.7)),
        (770.451, 1.619, None),
        (9.327, 1.9, (1.66547, 55.2)),
        (-28.836, 0.7, (1.84666, 23.8)),  # 15
        (5.49, d16, None),
        (8.399, 2.15, (1.8047, 41)),
        (18.335, d18, None),
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
