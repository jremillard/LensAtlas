"""US8094382B2/table-37: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 14.875, 2.871, 3.292, 0.591774),
    2: (9.62, 3.7, 5.733, 8.024, 2.952, 0.593205),
    3: (19.42, 6.0, 0.992, 18.706, 1.413, 0.599242),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.745e-04, 2.216e-05, -6.238e-07, 5.114e-09),
    4: (0.0, -1.287e-03, 3.475e-05, -1.393e-06, 0.0),
    5: (0.0, -6.656e-04, 5.393e-06, -5.194e-07, 0.0),
    6: (0.0, -2.304e-04, -6.08e-06, 0.0, 0.0),
    10: (0.0, -2.577e-03, -3.048e-04, -4.118e-05, -1.786e-07),
    11: (0.0, 1.295e-03, -9.968e-05, -7.221e-05, 6.361e-06),
    12: (0.0, 6.674e-04, -2.151e-05, 9.254e-07, 0.0),
    13: (0.0, 9.647e-04, -3.374e-05, 1.151e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.028, 0.7, (1.713, 53.9)),  # 1: stop
        (6.443, 1.769, None),
        (11.672, 0.9, (1.54358, 55.7)),
        (6.159, 0.486, None),
        (6.721, 2.2, (1.60641, 27.2)),  # 5
        (16.211, d6, None),
        (4.886, 2.0, (1.883, 40.8)),
        (-8.499, 0.5, (1.76182, 26.6)),
        (5.019, 0.711, None),
        (4.748, 1.1, (1.54358, 55.7)),  # 10
        (5.509, d11, None),
        (17.952, 1.8, (1.54358, 55.7)),
        (-36.133, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 55.7)),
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
