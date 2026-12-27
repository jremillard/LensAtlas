"""US7773310B2/embodiment-2: zoom lens, 11 elements, 4.57 to 25.16 mm, f/2.52 to 3.12. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d16, d19
    1: (4.57, 2.519, 0.5, 11.493, 6.458, 1.251),
    2: (11.754, 2.574, 6.846, 5.147, 4.016, 3.693),
    3: (25.16, 3.123, 10.559, 1.434, 4.013, 3.691),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.48337e-05, -5.79595e-08, -3.03481e-10),
    8: (0.0, 6.86634e-05, -1.85722e-07, 5.92016e-10),
    15: (0.0, -2.05601e-04, -5.12977e-06, -1.44324e-08),
    16: (0.0, 1.45573e-05, -4.64679e-06, -2.9408e-08),
    17: (0.0, -1.84066e-04, 7.11174e-07, 2.96146e-10),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-125.18, 0.7386, (1.84666, 23.78)),  # 1
        (21.2, 1.8614, (1.618, 63.39)),
        (119.19, 1.7361, None),
        (0.0, 7.5046, (1.834, 37.34)),
        (0.0, 7.5046, (1.834, 37.34)),  # 5
        (0.0, 0.2, None),
        (14.2, 3.0212, (1.62263, 58.16)),
        (-24.7, d8, None),
        (-141.7, 0.7, (1.883, 40.8)),
        (7.39, 1.0096, None),  # 10
        (-7.83, 0.7097, (1.83481, 42.72)),
        (7.06, 1.4626, (1.92286, 20.88)),
        (-60.3, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (10.66, 1.8405, (1.62263, 58.16)),  # 15
        (-28.05, d16, None),
        (22.74, 2.2968, (1.80139, 45.45)),
        (-9.02, 0.747, (1.92286, 20.88)),
        (-20.59, d19, None),
        (-119.96, 0.7, (1.90366, 31.32)),  # 20
        (5.7, 2.438, (1.48749, 70.44)),
        (-10.44, 5.0636, None),
        (0.0, 1.12, (1.55232, 63.4)),
        (0.0, 0.43, (1.56384, 60.83)),
        (0.0, 1.0, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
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
