"""US8094382B2/table-29: zoom lens, 7 elements, 5 to 19.41 mm, f/2.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.6, 15.422, 3.152, 3.158, 0.587916),
    2: (9.62, 3.7, 6.031, 8.588, 2.744, 0.584877),
    3: (19.41, 5.9, 0.919, 18.981, 1.83, 0.574881),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.106e-04, 2.22e-05, -6.5e-07, 2.771e-09),
    4: (0.0, -1.223e-03, 4.536e-05, -1.917e-06, 0.0),
    5: (0.0, -6.219e-04, 1.581e-05, -6.449e-07, 0.0),
    6: (0.0, -2.584e-04, 1.054e-06, 0.0, 0.0),
    10: (0.0, -2.668e-03, -3.241e-04, -6.194e-05, 1.882e-06),
    11: (0.0, 1.534e-03, -1.814e-04, -8.794e-05, 8.495e-06),
    12: (0.0, 6.196e-04, -1.516e-05, 7.013e-07, 0.0),
    13: (0.0, 1.049e-03, -2.768e-05, 9.258e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.936, 0.7, (1.713, 53.9)),  # 1: stop
        (6.998, 1.551, None),
        (11.905, 0.9, (1.54358, 55.7)),
        (6.059, 0.549, None),
        (6.963, 2.2, (1.60641, 27.2)),  # 5
        (21.709, d6, None),
        (4.861, 2.0, (1.883, 40.8)),
        (-7.772, 0.5, (1.76182, 26.6)),
        (4.92, 0.55, None),
        (4.359, 1.1, (1.54358, 55.7)),  # 10
        (4.558, d11, None),
        (28.646, 1.9, (1.54358, 55.7)),
        (-13.323, d13, None),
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
