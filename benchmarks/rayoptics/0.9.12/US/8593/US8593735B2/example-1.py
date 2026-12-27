"""US8593735B2/example-1: zoom lens, 9 elements, 4.33 to 51.96 mm, f/3.24 to 6.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d16, d18
    1: (4.33, 3.24, 0.25, 10.04, 2.96, 3.4),
    2: (13.25, 5.58, 6.78, 5.03, 12.26, 2.12),
    3: (51.96, 6.62, 18.94, 0.7, 15.98, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.862, 3.8352e-04, 0.0, 0.0),
    14: (0.0, 1.3633e-04, 0.0, 0.0),
    16: (0.0, 2.70393e-03, 2.83818e-04, 1.94964e-05),
    18: (0.0, 4.39028e-04, -3.27677e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.321, 0.7, (1.84666, 23.78)),  # 1
        (15.861, 2.25, (1.72916, 54.68)),
        (75.647, 0.1, None),
        (28.092, 1.29, (1.816, 46.62)),
        (64.546, d5, None),  # 5
        (60.757, 0.3, (1.883, 40.76)),
        (4.613, 2.3, None),
        (-15.657, 0.3, (1.816, 46.62)),
        (19.31, 0.1, None),
        (9.524, 1.22, (1.94595, 17.98)),  # 10
        (63.058, d11, None),
        (0.0, 0.3, None),  # 12: stop
        (4.259, 2.04, (1.58313, 59.38)),
        (-16.341, 0.1, None),
        (10.379, 2.4, (2.10223, 16.77)),  # 15
        (4.561, d16, None),
        (-837.462, 1.8, (1.52542, 55.78)),
        (-8.355, d18, None),
        (0.0, 0.3, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
