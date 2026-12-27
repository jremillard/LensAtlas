"""US8836846B2/example-5: zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.61 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d5, d15, d18, d20
    1: (16.48, 3.61, 23.943, 3.195, 3.09, 13.269925),
    2: (28.2, 4.78, 10.217, 4.486, 4.95, 19.313723),
    3: (48.5, 5.78, 0.8, 8.975, 6.35, 26.008725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.115808, -1.54598e-05, -3.86239e-07, 2.43671e-09, -2.2579e-11),
    6: (0.0, -1.15409e-05, 3.13049e-07, -1.10584e-08, -8.28589e-11),
    7: (0.0, -5.42719e-07, 4.95889e-07, -1.97757e-08, 3.60147e-11),
    18: (0.220221, 1.0339e-04, -9.9513e-07, 1.28987e-09, 1.71099e-11),
    19: (0.0, -7e-05, 1.00132e-06, -8.01953e-09, -1.90801e-11),
    20: (0.0, -8.33942e-05, 7.25326e-07, -2.80393e-09, -4.4259e-11),
}  # fmt: skip


def rows(d5, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.693, 1.0, (1.881, 40.14)),  # 1
        (13.288, 0.1, (1.5342, 41.73)),
        (12.0, 4.547, None),
        (18.821, 2.069, (2.00272, 19.32)),
        (28.0, d5, None),  # 5
        (13.539, 2.216, (1.6935, 53.2)),
        (169.553, 1.8, None),
        (0.0, 0.5, None),  # 8: stop
        (10.117, 3.293, (1.497, 81.61)),
        (-37.873, 0.7, (1.834, 37.34)),  # 10
        (8.635, 1.172, None),
        (16.439, 2.237, (1.48749, 70.45)),
        (-28.709, 1.35, None),
        (25.097, 1.191, (1.48749, 70.45)),
        (73.7, d15, None),  # 15
        (-36.69, 0.7, (1.6968, 55.46)),
        (25.023, 0.15, (1.5342, 41.73)),
        (32.262, d18, None),
        (53.465, 2.065, (1.83441, 37.28)),
        (-254.71, d20, None),  # 20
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
