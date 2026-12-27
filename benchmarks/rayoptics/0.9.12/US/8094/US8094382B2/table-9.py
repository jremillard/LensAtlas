"""US8094382B2/table-9: zoom lens, 7 elements, 5 to 19.42 mm, f/2.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.6, 14.737, 3.119, 2.98, 0.587441),
    2: (9.62, 3.7, 5.722, 8.385, 2.652, 0.586044),
    3: (19.42, 6.0, 0.949, 18.758, 1.601, 0.579158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.948e-05, 1.423e-05, -5.036e-07, 4.426e-09),
    4: (0.0, -7.445e-04, 2.971e-05, -1.599e-06, 0.0),
    5: (0.0, -5.205e-04, 7.716e-06, -7.044e-07, 0.0),
    6: (0.0, -1.796e-04, -1.107e-06, 0.0, 0.0),
    10: (0.0, -3.472e-03, -3.413e-04, -6.872e-05, 1.16e-06),
    11: (0.0, 7.712e-04, -1.059e-04, -1.065e-04, 1.082e-05),
    12: (0.0, 5.751e-04, -2.896e-05, 9.558e-07, 0.0),
    13: (0.0, 9.516e-04, -4.898e-05, 1.354e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.766, 0.7, (1.713, 53.9)),  # 1: stop
        (7.59, 1.586, None),
        (15.575, 1.0, (1.54358, 55.7)),
        (5.873, 0.514, None),
        (6.225, 2.1, (1.60641, 27.2)),  # 5
        (17.212, d6, None),
        (4.732, 2.0, (1.883, 40.8)),
        (-7.32, 0.5, (1.76182, 26.6)),
        (4.754, 0.55, None),
        (4.551, 1.1, (1.54358, 55.7)),  # 10
        (4.86, d11, None),
        (21.432, 1.8, (1.54358, 55.7)),
        (-15.612, d13, None),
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
