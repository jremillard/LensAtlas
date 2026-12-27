"""US8928993B2/example-4: zoom lens, 8 elements, 5.03 to 24.14 mm, f/1.93 to 3.02. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (5.03, 1.93, 0.3, 18.53, 6.16, 2.8),
    2: (11.0, 2.39, 5.92, 6.56, 6.99, 6.12),
    3: (24.14, 3.02, 14.81, 1.45, 12.26, 7.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.2847e-04, -1.80647e-06, -5.88729e-08),
    11: (0.0, 1.0619e-04, 1.88197e-08, 0.0),
    15: (0.0, -1.19691e-04, 1.16742e-06, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.317, 2.07, (1.497, 81.61)),  # 1
        (136.73, d2, None),
        (51.381, 0.7, (1.91082, 35.25)),
        (6.845, 3.28, None),
        (-19.045, 0.6, (1.816, 46.62)),  # 5
        (52.685, 0.2, None),
        (18.317, 1.39, (1.92286, 18.9)),
        (-132.373, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (7.433, 1.99, (1.58313, 59.38)),  # 10
        (-26.249, 0.1, None),
        (8.035, 2.16, (1.91082, 35.25)),
        (-75.166, 0.45, (1.8081, 22.76)),
        (4.371, d14, None),
        (9.5, 1.8, (1.52542, 55.78)),  # 15
        (50.374, d16, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
