"""US7599123B2/example-3: zoom lens, 12 elements, 18.54 to 53.4 mm, f/3.62 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d15, d20
    1: (18.54, 3.62, 34.178, 2.47, 12.113, 37.721511),
    2: (35.11, 3.62, 12.471, 7.827, 6.756, 50.836357),
    3: (53.4, 5.78, 5.531, 12.067, 2.517, 65.212738),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.7921e-05, 2.5696e-08, -1.1686e-12, 1.8642e-13),
}  # fmt: skip


def rows(d6, d11, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.437, 1.5, (1.5168, 64.12)),  # 1
        (17.205, 0.1, (1.55389, 38.09)),
        (15.012, 10.8, None),
        (-60.085, 1.0, (1.5168, 64.12)),
        (30.716, 3.0, (1.71736, 29.52)),  # 5
        (152.832, d6, None),
        (46.938, 2.5, (1.5168, 64.12)),
        (-50.104, 0.2, None),
        (23.342, 3.6, (1.5168, 64.12)),
        (-36.867, 1.5, (1.7552, 27.51)),  # 10
        (1555.847, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (-47.357, 2.0, (1.7495, 35.04)),
        (-11.884, 1.0, (1.71999, 50.24)),
        (37.372, d15, None),  # 15
        (-243.758, 2.7, (1.5168, 64.12)),
        (-23.094, 0.1, None),
        (65.009, 4.8, (1.5168, 64.12)),
        (-15.997, 1.0, (1.7495, 35.04)),
        (-52.132, d20, None),  # 20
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
