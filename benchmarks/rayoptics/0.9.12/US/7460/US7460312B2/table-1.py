"""US7460312B2/table-1: zoom lens, 8 elements, 7.5 to 21.4 mm, f/2.9 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d12, d19
    1: (7.5, 2.9, 15.13, 6.32, 0.575767),
    2: (12.5, 3.7, 6.73, 11.15, 0.579776),
    3: (21.4, 5.2, 1.5, 19.76, 0.573706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.1755e-04, 2.0551e-06, 1.375e-07, -6.2718e-09),
    4: (0.0, -6.3487e-04, 1.5213e-05, -3.8971e-07, -1.1173e-09),
    5: (0.0, -2.1071e-04, 1.1963e-05, -2.0084e-07, 0.0),
    6: (0.0, -4.4152e-05, 8.496e-06, 6.022e-08, 0.0),
    8: (0.0, -5.4722e-04, -3.1157e-06, -1.239e-06, 0.0),
    9: (0.0, 8.203e-05, -7.6017e-06, -9.2353e-07, 0.0),
    13: (0.0, -1.3263e-06, 2.5113e-07, -1.6452e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.0, 0.8, (1.883, 40.8)),  # 1
        (7.002, 2.77, None),
        (-872.134, 1.0, (1.69007, 53)),
        (17.275, 1.19, None),
        (11.565, 2.12, (1.83291, 24.1)),  # 5
        (25.784, d6, None),
        (0.0, 0.6, None),  # 7: stop
        (7.087, 2.59, (1.618, 63.4)),
        (-16.228, 0.1, None),
        (10.944, 1.97, (1.804, 46.6)),  # 10
        (-7.357, 1.0, (1.801, 35)),
        (4.328, d12, None),
        (37.979, 2.43, (1.688, 55.8)),
        (-15.04, 1.17, (1.84666, 23.8)),
        (-20.805, 2.13, None),  # 15
        (0.0, 0.9, (1.51633, 64.1)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d19, None),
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
