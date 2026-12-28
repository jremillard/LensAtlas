"""US20100220400A1/example-4: zoom lens, 18 elements, 18.5 to 195 mm, f/3.58 to 5.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d25, d32
    1: (18.5, 3.58, 2.07, 29.4, 7.5, 38),
    2: (70.24, 5.11, 38, 11, 2, 67.28),
    3: (195, 5.89, 60, 1.8, 0.4, 80.45),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 1.85064e-05, -5.88122e-08, 1.30157e-10, -1.19816e-13),
    14: (0.0, 6.90787e-07, -1.55867e-08, -1.21063e-10, 7.0736e-13),
    21: (0.0, 8.67713e-06, 2.45288e-09, 0.0, 0.0),
    26: (0.0, -1.85346e-05, 3.98364e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.6264, 2.0, (1.85026, 32.35)),  # 1
        (64.5215, 8.8, (1.497, 81.61)),
        (-502.5306, 0.1, None),
        (60.4775, 6.3, (1.603, 65.47)),
        (295.9384, d5, None),  # 5
        (757.8898, 0.15, (1.55389, 38.09)),
        (150, 1.2, (1.816, 46.63)),
        (14.7418, 6.5, None),
        (-37.4285, 1.0, (1.816, 46.63)),
        (855.9338, 0.1, None),  # 10
        (36.4002, 4.8, (1.84666, 23.78)),
        (-38.2802, 0.9, None),
        (-25.9865, 1.0, (1.788, 47.38)),
        (250.1396, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (39.9769, 3.0, (1.603, 65.47)),
        (-39.9769, 0.1, None),
        (27.0291, 3.6, (1.497, 81.61)),
        (-30.9025, 1.0, (1.85026, 32.35)),
        (15022.6378, 3.0, None),  # 20
        (-47.6472, 0.1, (1.55389, 38.09)),
        (-54.8674, 1.0, (1.7725, 49.61)),
        (28.9153, 1.8, (1.80518, 25.43)),
        (77.8261, 2.6, None),
        (0.0, d25, None),  # 25
        (74.7506, 4.4, (1.676974, 54.52)),
        (-32.8683, 0.6, None),
        (113.7229, 4.0, (1.48749, 70.24)),
        (-31.3823, 1.4, (1.834, 37.17)),
        (57.5744, 1.5, None),  # 30
        (-127.9425, 3.3, (1.5168, 64.12)),
        (-27.8519, d32, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
