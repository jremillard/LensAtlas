"""US7502172B2/example-10: zoom lens, 7 elements, 6.51 to 18.59 mm, f/3.03 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.51, 3.03, 12.97, 2.3, 2.66),
    2: (10.85, 4.15, 6.84, 6.5, 2.32),
    3: (18.59, 6.0, 2.43, 12.85, 2.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.452, -7.3668e-05, -5.3921e-06, 2.67986e-07, -3.93094e-09),
    2: (1.669, 6.12523e-04, -3.17858e-05, 1.00832e-06, -1.31321e-08),
    3: (0.05, -7.13822e-04, 1.59206e-05, 0.0, 0.0),
    4: (39.707, 1.97205e-03, 8.50652e-05, 0.0, 0.0),
    11: (-2.436, -4.92654e-04, -1.21534e-06, 5.08409e-07, -9.44459e-09),
    12: (-2.062, -2.07213e-03, 6.44774e-05, 1.6431e-07, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.342, 0.9, (1.49585, 81.29)),  # 1
        (24.778, d2, None),
        (4.605, 1.53, (1.8061, 40.92)),
        (-19.256, 0.3, None),
        (18.633, 1.08, (1.788, 47.37)),  # 5
        (-18.633, 0.01, (1.56384, 60.67)),
        (-18.633, 0.5, (1.80518, 25.42)),
        (3.297, 0.5, None),
        (0.0, d9, None),  # 9: stop
        (-70.515, 2.34, (1.52542, 55.78)),  # 10
        (-6.314, d11, None),
        (-11.608, 1.0, (1.52542, 55.78)),
        (-10.178, 0.13, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
