"""US10222594B2/embodiment-4: zoom lens, 19 elements, 15.28 to 130.97 mm, f/3.67 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d28, d31, d33, d35
    1: (15.28, 3.67, 0.7, 20.09, 2.85, 3.7, 2.55, 6.46, 3.09, 5.02),
    2: (44.53, 5.67, 16.87, 6.9, 4.8, 1.76, 2.93, 6.08, 0.18, 25.0),
    3: (130.97, 6.3, 41.58, 1.79, 6.52, 0.04, 0.56, 8.46, 1.22, 30.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.58937e-06, -1.95268e-08, -3.41621e-11, 2.63094e-13),
    27: (0.0, 1.27786e-04, -1.34741e-07, 1.49999e-09, -1.87239e-11),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28, d31, d33, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.288, 0.8, (1.90366, 31.3)),  # 1
        (42.375, 6.15, (1.497, 81.5)),
        (449.226, 0.15, None),
        (44.172, 5.03, (1.60311, 60.6)),
        (268.446, d5, None),  # 5
        (95.003, 0.8, (1.8515, 40.8)),
        (11.663, 5.2, None),
        (-36.717, 0.7, (1.816, 46.6)),
        (29.723, 0.15, None),
        (27.029, 4.49, (1.85478, 24.8)),  # 10
        (-22.072, -0.14, None),
        (-21.609, 0.65, (1.83481, 42.7)),
        (-290.245, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (18.501, 1.61, (1.56384, 60.7)),  # 15
        (143.057, 0.51, None),
        (14.062, 0.9, (2.001, 29.1)),
        (10.124, 4.02, (1.497, 81.5)),
        (-354.111, d19, None),
        (-28.966, 1.69, (1.90366, 31.3)),  # 20
        (-13.305, 0.5, (1.6968, 55.5)),
        (38.632, d22, None),
        (23.532, 3.07, (1.58913, 61.1)),
        (-24.593, 0.8, (1.84666, 23.8)),
        (508.567, 0.76, None),  # 25
        (17.126, 2.93, (1.58313, 59.4)),
        (-84.305, 0.17, None),
        (0.0, d28, None),
        (95.836, 1.63, (1.76182, 26.5)),
        (-1029.176, 1.59, (1.6968, 55.5)),  # 30
        (15.8, d31, None),
        (-31.845, 0.65, (1.713, 53.9)),
        (-76.964, d33, None),
        (27.717, 3.5, (1.48749, 70.2)),
        (232.654, d35, None),  # 35
        (0.0, 1.0, (1.544, 60)),
        (0.0, 2.07, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))
