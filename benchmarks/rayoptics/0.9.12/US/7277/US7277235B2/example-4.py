"""US7277235B2/example-4: zoom lens, 16 elements, 18.54 to 131 mm, f/3.8 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d20, d28
    1: (18.54, 3.8, 2.51, 17.64, 14.4674, 38.003004),
    2: (70.0, 3.8, 32.84, 6.8, 4.3874, 61.005043),
    3: (131.0, 5.9, 43.08, 2.9, 1.1474, 72.348373),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.0739e-05, 6.2727e-09, -1.235e-10, 4.9983e-13),
    26: (-1.0, -2.7766e-05, -2.0049e-08, -1.5429e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.9952, 1.5, (1.84666, 23.78)),  # 1
        (69.9752, 8.2235, (1.618, 63.38)),
        (-460.9193, 0.1, None),
        (50.4345, 5.5939, (1.6968, 55.52)),
        (123.3902, d5, None),  # 5
        (146.296, 0.2, (1.55389, 38.09)),
        (127.5372, 1.0, (1.804, 46.58)),
        (14.2844, 5.4973, None),
        (-36.3574, 0.9, (1.7725, 49.61)),
        (77.5767, 0.1, None),  # 10
        (29.5571, 4.3194, (1.84666, 23.78)),
        (-28.7383, 0.4258, None),
        (-22.9928, 0.9, (1.8061, 40.94)),
        (85.0453, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (29.9631, 1.0, (1.7725, 49.61)),
        (19.5204, 2.8, (1.51633, 64.14)),
        (-59.0056, 0.6843, None),
        (-23.2552, 0.9, (1.7725, 49.61)),
        (-37.5814, d20, None),  # 20
        (29.8651, 3.909, (1.48749, 70.24)),
        (-83.2754, 2.742, None),
        (38.523, 6.0, (1.497, 81.61)),
        (-5133.443, 5.7732, (1.84666, 23.78)),
        (44.4688, 1.7212, None),  # 25
        (64.6715, 0.1, (1.55389, 38.09)),
        (69.8192, 5.2636, (1.48749, 70.24)),
        (-54.9618, d28, None),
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
