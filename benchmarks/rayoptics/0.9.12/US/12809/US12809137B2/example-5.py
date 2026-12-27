"""US12809137B2/example-5: zoom lens, 8 elements, 12.36 to 25.95 mm, f/5.11 to 6.72. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (12.36, 5.11, 25.21, 14.14, 1.36, 17.13),
    2: (17.48, 5.76, 13.22, 11.77, 3.77, 21.69),
    3: (25.95, 6.72, 3.05, 9.97, 10.55, 22.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.6033378e-05, -2.1999331e-07, 4.8822084e-10, -1.0589209e-12, 1.4071535e-15),
    4: (0.0, 6.6795711e-06, -3.6427945e-07, -3.2165712e-10, -5.4220809e-12, 3.9724374e-15),
    7: (0.0, 1.4050995e-05, 7.4115657e-07, -1.7581017e-08, 8.7649421e-10, 0.0),
    8: (0.0, 5.6135431e-05, 4.2733355e-07, 1.2037813e-08, 3.1110738e-10, 0.0),
    16: (0.0, 3.9122941e-05, 1.0989111e-06, -3.8622431e-08, 4.6690187e-10, -2.4619952e-12),
    17: (0.0, 1.1591373e-04, 6.0773125e-07, -1.3493986e-08, 1.0966094e-10, -4.8517534e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.9272, 0.9998, (1.755, 52.32)),  # 1
        (15.0602, 7.021, None),
        (254.7104, 2.5, (1.54436, 56.03)),
        (13.8159, 1.7827, None),
        (21.8371, 2.309, (1.95906, 17.47)),  # 5
        (33.4734, d6, None),
        (10.3948, 1.6036, (1.66121, 20.35)),
        (18.2077, 1.2913, None),
        (34.1509, 0.4938, (2.00272, 19.32)),
        (11.8031, 0.3508, None),  # 10
        (18.4388, 2.0135, (1.72916, 54.68)),
        (-29.0621, 3.1669, None),
        (0.0, d13, None),  # 13: stop
        (77.0127, 3.2501, (1.43875, 94.66)),
        (-15.6899, d15, None),  # 15
        (-25.2836, 3.0, (1.54436, 56.03)),
        (-264.3575, d17, None),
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
