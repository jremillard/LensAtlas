"""US7911708B2/example-8: zoom lens, 10 elements, 5.2 to 29.75 mm, f/3 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 3.0, 2.1379, 7.18427, 3.36244, 2.79157),
    2: (15.0, 4.4, 14.42833, 1.67597, 2.2901, 10.64603),
    3: (29.75, 5.7, 24.00163, 0.43506, 13.14988, 8.11865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (8.7918, 8.1582e-05, -2.4302e-06, 0.0, 0.0),
    9: (-100.0, 4.6861e-04, 2.2519e-05, -1.7099e-06, 9.8852e-08),
    11: (-0.1603, -2.5183e-04, 4.9179e-06, 0.0, 0.0),
    15: (-49.4719, 7.7657e-04, 1.289e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.6412, 0.8, (2.00069, 25.46)),  # 1
        (28.2157, 3.0, (1.6968, 55.52)),
        (-248.3988, d3, None),
        (20.3283, 0.7, (1.85135, 40.1)),
        (4.7773, 3.0, None),  # 5
        (-7.1182, 0.6, (1.755, 52.29)),
        (15.3756, 0.3, None),
        (8.776, 1.4, (1.82114, 24.06)),
        (-67.1622, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.3306, 1.5, (1.76802, 49.23)),
        (8.1228, 0.1, None),
        (6.787, 0.8, (1.90366, 31.31)),
        (2.6931, 2.9, (1.59201, 67.05)),
        (-17.9542, 0.3, None),  # 15
        (0.0, 0.7, None),
        (18.1191, 0.6, (1.883, 40.77)),
        (10.8949, d18, None),
        (15.5342, 1.1, (1.5168, 64.12)),
        (31.5412, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.12)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, 0.406242, None),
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
