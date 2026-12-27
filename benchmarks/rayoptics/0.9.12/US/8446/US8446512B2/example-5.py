"""US8446512B2/example-5: zoom lens, 7 elements, 15 to 43.2 mm, f/3.88 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (15.0, 3.88, 26.33, 2.38, 6.14),
    2: (31.5, 5.6, 6.78, 10.52, 12.57),
    3: (43.2, 6.83, 2.0, 15.55, 17.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.447, -8.16356e-06, -1.43419e-08, -3.50802e-10, 0.0),
    10: (0.0, 3.33768e-04, 3.18128e-06, 5.43295e-08, 2.44257e-09),
    12: (0.0, 4.04315e-05, -2.89519e-07, 2.58942e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1364.48, 1.0, (1.7432, 49.34)),  # 1
        (12.109, 4.34, None),
        (19.946, 2.79, (1.8081, 22.76)),
        (40.0, d4, None),
        (0.0, 1.18, None),  # 5: stop
        (9.255, 2.9, (1.8061, 40.92)),
        (84.927, 1.37, (1.7552, 27.51)),
        (6.912, 0.37, None),
        (7.518, 4.39, (1.52542, 55.78)),
        (43.935, d10, None),  # 10
        (271.958, 1.0, (1.52542, 55.78)),
        (27.27, d12, None),
        (144.46, 4.5, (1.51633, 64.14)),
        (-27.024, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),  # 15
        (0.0, 1.0, None),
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
