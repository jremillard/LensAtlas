"""US8994842B2/example-7: zoom lens, 7 elements, 14.28 to 41.16 mm, f/3.57 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15
    1: (14.28, 3.57, 29.13, 4.7, 19.29),
    2: (24.24, 4.5, 12.16, 2.82, 33.49),
    3: (41.16, 5.75, 1.49, 1.77, 54.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.11364e-04, 8.1306e-07, -2.24802e-09),
    4: (-0.898, -2.51039e-04, 1.13086e-06, -3.96041e-09),
    12: (0.0, -7.69683e-06, 4.56052e-07, -1.10023e-09),
    13: (0.0, 1.09613e-04, 5.93303e-07, -6.97149e-10),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.716, 1.8, (1.7725, 49.6)),  # 1
        (12.994, 3.48, None),
        (15.0, 2.0, (1.52542, 55.78)),
        (9.962, 5.09, None),
        (25.859, 2.41, (1.84666, 23.78)),  # 5
        (58.616, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (13.134, 4.42, (1.51742, 52.43)),
        (-39.703, 2.93, None),
        (-18.897, 1.0, (1.80518, 25.42)),  # 10
        (540.572, 7.83, None),
        (17.196, 3.47, (1.497, 81.61)),
        (-32.702, d13, None),
        (1181.654, 1.2, (1.7725, 49.6)),
        (41.991, d15, None),  # 15
        (0.0, 3.5, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
