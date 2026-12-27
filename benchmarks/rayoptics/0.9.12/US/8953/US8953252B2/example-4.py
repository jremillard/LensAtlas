"""US8953252B2/example-4: zoom lens, 8 elements, 4.65 to 20.49 mm, f/3.72 to 6.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.65, 3.72, 0.3, 10.03, 3.64, 4.53),
    2: (12.37, 5.83, 4.63, 3.63, 11.87, 3.21),
    3: (34.61, 6.89, 15.1, 0.1, 15.52, 3.0),
    4: (7.9, 4.9, 1.03, 5.64, 8.47, 3.65),
    5: (20.49, 6.87, 9.1, 1.87, 15.43, 3.0),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 9.03643e-06, 0.0),
    7: (0.0, -3.35623e-04, 0.0),
    8: (0.0, -1.99627e-04, 0.0),
    10: (0.0, -6.62016e-04, 0.0),
    12: (0.0, -2.2096e-03, -2.48285e-04),
    15: (0.0, 1.86945e-03, 0.0),
    17: (0.0, 8.25458e-04, -1.54961e-05),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.433, 0.7, (1.63493, 23.9)),  # 1
        (12.212, 0.1, None),
        (12.511, 2.6, (1.53071, 55.69)),
        (-85.562, d4, None),
        (-2720.642, 0.29, (1.72916, 54.68)),  # 5
        (5.03, 2.32, None),
        (-25.429, 1.67, (1.63493, 23.9)),
        (-7.702, 0.4, None),
        (-7.025, 0.6, (1.53071, 55.69)),
        (-114.323, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (3.39, 1.21, (1.58313, 59.38)),
        (-18.447, 0.1, None),
        (5.929, 0.7, (1.63493, 23.9)),
        (2.685, d15, None),  # 15
        (-30.855, 1.25, (1.53071, 55.69)),
        (-9.547, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.53, None),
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
