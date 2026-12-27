"""US8094382B2/table-21: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.481, 3.249, 2.941, 0.590087),
    2: (9.62, 3.7, 6.085, 8.415, 2.61, 0.591854),
    3: (19.42, 5.9, 1.0, 18.454, 1.813, 0.592979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.006e-03, -2.516e-05, 3.418e-07, -3.173e-09),
    4: (0.0, 3.805e-04, 3.17e-05, -1.575e-06, 0.0),
    5: (0.0, -9.179e-04, 4.467e-05, -1.329e-06, 1.286e-09),
    6: (0.0, -6.248e-04, 2.167e-05, -6.199e-07, 0.0),
    10: (0.0, -2.206e-03, -2.499e-04, -7.006e-05, 1.612e-07),
    11: (0.0, 2.396e-03, -6.754e-07, -9.791e-05, 7.753e-06),
    12: (0.0, 4.901e-04, -2.937e-05, 1.214e-06, 0.0),
    13: (0.0, 9.244e-04, -4.765e-05, 1.605e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.734, 0.7, (1.64, 60.2)),  # 1: stop
        (9.26, 0.953, None),
        (16.0, 0.9, (1.54358, 55.7)),
        (5.982, 1.147, None),
        (6.38, 2.2, (1.60641, 27.2)),  # 5
        (11.603, d6, None),
        (4.771, 2.0, (1.883, 40.8)),
        (-7.508, 0.5, (1.74077, 27.8)),
        (4.174, 0.218, None),
        (4.126, 1.1, (1.54358, 55.7)),  # 10
        (5.03, d11, None),
        (19.891, 1.8, (1.54358, 55.7)),
        (-14.999, d13, None),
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
