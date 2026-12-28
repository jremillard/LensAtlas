"""US7599123B2/example-4: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d16, d21
    1: (18.54, 3.62, 29.667, 3.387, 12.84, 38.94565),
    2: (34.98, 3.62, 8.795, 9.401, 6.825, 51.591753),
    3: (53.4, 5.78, 1.972, 13.975, 2.251, 66.284585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.6242e-05, 3.2405e-08, -3.883e-11, 2.2801e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.484, 1.9, (1.5168, 64.12)),  # 1
        (16.6, 0.15, (1.55389, 38.09)),
        (14.825, 10.1, None),
        (-112.632, 1.3, (1.5168, 64.12)),
        (33.442, 1.2, None),  # 5
        (30.217, 2.9, (1.71736, 29.52)),
        (78.165, d7, None),
        (35.638, 1.0, (1.7552, 27.51)),
        (17.633, 4.1, (1.5168, 64.12)),
        (-45.157, 0.1, None),  # 10
        (21.687, 2.2, (1.5168, 64.12)),
        (82.472, d12, None),
        (0.0, 1.8, None),  # 13: stop
        (-39.396, 2.1, (1.78472, 25.68)),
        (-13.917, 1.0, (1.71999, 50.24)),  # 15
        (45.536, d16, None),
        (-104.847, 2.8, (1.5168, 64.12)),
        (-20.902, 0.1, None),
        (71.133, 5.4, (1.5168, 64.12)),
        (-15.27, 1.0, (1.72825, 28.46)),  # 20
        (-51.354, d21, None),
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
