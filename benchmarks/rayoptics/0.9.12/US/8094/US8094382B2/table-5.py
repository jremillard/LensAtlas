"""US8094382B2/table-5: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.185, 2.926, 3.196, 0.588376),
    2: (9.62, 3.8, 5.994, 8.326, 2.673, 0.586716),
    3: (19.42, 6.0, 0.956, 18.406, 1.606, 0.580271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.71e-04, 2.171e-05, -3.441e-07, -2.859e-09),
    4: (0.0, -1.076e-03, 2.597e-05, -6.72e-07, 0.0),
    10: (0.0, -2.769e-03, -2.695e-04, -7.599e-05, 1.75e-06),
    11: (0.0, 1.583e-03, -5.542e-05, -1.187e-04, 1.074e-05),
    12: (0.0, 4.704e-04, -2.924e-05, 7.774e-07, 0.0),
    13: (0.0, 8.178e-04, -4.361e-05, 1.022e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.0, 0.7, (1.72, 50.3)),  # 1: stop
        (6.483, 2.133, None),
        (13.103, 1.0, (1.54358, 55.7)),
        (10.708, 0.2, None),
        (10.854, 1.5, (1.94595, 18)),  # 5
        (16.478, d6, None),
        (4.748, 1.8, (1.883, 40.8)),
        (-7.911, 0.6, (1.76182, 26.6)),
        (4.7, 0.55, None),
        (4.339, 1.1, (1.54358, 55.7)),  # 10
        (4.794, d11, None),
        (28.719, 1.8, (1.54358, 55.7)),
        (-13.69, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d17, None),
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
