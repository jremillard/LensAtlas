"""US7136231B2/example-8: zoom lens, 18 elements, 28.8 to 290.99 mm, f/3.99 to 5.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d14, d26, d31
    1: (28.8, 3.99, 1.5536, 27.3832, 6.0825, 39.56871),
    2: (100.0, 5.31, 35.968, 12.267, 2.2082, 75.27933),
    3: (290.99, 5.9, 60.9566, 1.0, 1.5269, 91.825438),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-6.3669, 6.2843e-06, 7.317e-09, -6.0486e-11, 1.9131e-13),
    18: (0.0, -2.8655e-06, 7.408e-09, 3.4886e-11, -1.9586e-14),
    28: (0.0, 1.1991e-05, -8.1306e-09, 1.085e-10, -7.3969e-13),
}  # fmt: skip


def rows(d5, d14, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.2544, 1.9, (1.84666, 23.78)),  # 1
        (67.4338, 7.6, (1.497, 81.61)),
        (-870.3714, 0.1, None),
        (63.9756, 4.95, (1.497, 81.61)),
        (169.1582, d5, None),  # 5
        (170.7827, 0.2, (1.51742, 52.42)),
        (116.1866, 1.15, (1.72916, 54.66)),
        (17.5797, 6.35, None),
        (-44.134, 1.0, (1.7725, 49.61)),
        (69.9097, 0.1, None),  # 10
        (37.252, 4.3, (1.84666, 23.78)),
        (-47.1656, 1.85, None),
        (-25.1574, 0.9, (1.83481, 42.72)),
        (-206.1842, d14, None),
        (22.9038, 5.25, (1.62041, 60.29)),  # 15
        (-75.3318, 0.8, (1.8061, 40.94)),
        (1045.3379, 0.1, None),
        (100.0, 1.45, (1.58913, 61.18)),
        (167.7113, 1.0, None),
        (0.0, 4.75, None),  # 20: stop
        (33.2835, 4.75, (1.603, 65.47)),
        (-32.1197, 0.8, (1.80518, 25.43)),
        (-82.2892, 3.2, None),
        (-23.5322, 0.8, (1.834, 37.17)),
        (323.3398, 1.8, (1.58913, 61.18)),  # 25
        (-277.1591, d26, None),
        (106.3107, 5.5, (1.58913, 61.18)),
        (-31.4892, 0.1, None),
        (126.8073, 8.1, (1.6668, 33.04)),
        (-15.4408, 0.9, (1.83481, 42.72)),  # 30
        (233.8464, d31, None),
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
