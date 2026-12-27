"""US8411370B2/embodiment-7: zoom lens, 12 elements, 4.8 to 85.53 mm, f/3.29 to 5.94. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d22
    1: (4.8, 3.29, 0.351, 18.242, 5.629, 2.838, 4.77),
    2: (17.7, 4.2, 15.075, 6.477, 2.362, 7.908, 9.39),
    3: (85.53, 5.94, 27.079, 0.45, 0.5, 23.001, 3.986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.96214e-05, -8.15292e-06, 7.73064e-08, 8.80942e-11),
    7: (0.0, -9.27232e-05, -5.60063e-06, 4.95224e-08, -3.05057e-08),
    10: (-2.64849, -1.64181e-04, 1.85119e-05, -7.79701e-07, 0.0),
    11: (0.0, -5.14569e-04, 2.00736e-05, -1.00151e-06, 7.73092e-09),
    15: (0.0, -5.16424e-04, -1.04692e-05, -4.58026e-07, 0.0),
    20: (0.0, -1.68363e-05, 1.38085e-06, -1.98138e-08, 2.19798e-11),
}  # fmt: skip


def rows(d5, d11, d17, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.343, 0.9, (1.84666, 23.78)),  # 1
        (32.65, 4.669, (1.497, 81.608)),
        (-128.654, 0.15, None),
        (25.788, 2.678, (1.72916, 54.674)),
        (53.848, d5, None),  # 5
        (26.879, 0.3, (1.85135, 40.105)),
        (5.762, 3.078, None),
        (-23.746, 0.45, (1.7725, 49.624)),
        (11.24, 0.25, None),
        (8.739, 1.769, (1.94595, 17.98)),  # 10
        (25.14, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (6.408, 1.5, (1.497, 81.608)),
        (-52.628, 1.2, None),
        (10.821, 1.686, (1.80139, 45.45)),  # 15
        (-15.16, 0.45, (1.8061, 33.269)),
        (6.586, d17, None),
        (34.203, 1.0, (1.497, 81.608)),
        (-34.203, d19, None),
        (15.0, 1.97, (1.77377, 47.167)),  # 20
        (-29.992, 0.449, (1.80518, 25.456)),
        (52.222, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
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
