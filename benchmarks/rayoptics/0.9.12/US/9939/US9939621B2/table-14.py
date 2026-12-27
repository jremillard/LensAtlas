"""US9939621B2/table-14: zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18
    1: (10.2, 3.6, 18.13, 2.12, 5.41, 12.89042),
    2: (18.6, 3.6, 6.61, 7.29, 8.01, 12.943472),
    3: (29.4, 3.6, 1.45, 13.58, 11.16, 12.815716),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.232e-04, -1.192e-06, 9.574e-09, -1.191e-11),
    4: (0.0, -9.802e-06, -1.437e-06, -1.507e-08, -7.874e-11),
    9: (0.0, 2.704e-05, 3.771e-06, -1.175e-07, 0.0),
    15: (0.0, 4.69e-04, 3.43e-05, -9.148e-07, 0.0),
    16: (0.0, 6.793e-04, 3.487e-05, -8.133e-07, 0.0),
    18: (0.0, 5.62e-05, -1.305e-06, 4.685e-09, 7.83e-12),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.892, 0.8, (1.745, 52.4)),  # 1
        (10.034, 1.71, None),
        (17.452, 1.0, (1.8512, 40)),
        (9.307, 0.98, None),
        (12.455, 2.27, (2.0007, 25.5)),  # 5
        (26.745, d6, None),
        (15.912, 1.59, (1.638, 61)),
        (-36.986, 1.13, None),
        (-14.015, 0.8, (1.4978, 82.6)),
        (-36.732, 1.15, None),  # 10
        (0.0, 0.9, None),  # 11: stop
        (13.073, 0.8, (1.6133, 35.8)),
        (5.489, 2.81, (1.4978, 82.6)),
        (-33.124, d14, None),
        (-32.118, 0.8, (1.5452, 63.7)),  # 15
        (43.926, d16, None),
        (-77.198, 2.73, (1.6263, 60.3)),
        (-16.492, d18, None),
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
