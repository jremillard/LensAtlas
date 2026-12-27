"""US9817218B2/embodiment-2: zoom lens, 14 elements, 16.48 to 33.95 mm, f/4.1 to 4.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d15, d17, d26
    1: (16.48, 4.1, 35.925, 5.404, 2.312, 24.289),
    2: (24.0, 4.09, 16.297, 5.416, 2.3, 32.19),
    3: (33.95, 4.09, 3.307, 4.865, 2.851, 41.848),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.7847e-05, -2.7556e-08, 2.7793e-11, -1.6945e-14, 4.51e-18),
    2: (-0.6398, 1.0302e-05, 3.0287e-08, -5.1404e-11, 2.4512e-14, 0.0),
    5: (-0.8831, 1.9716e-05, -7.7329e-09, -4.4147e-11, 2.7278e-13, -4.1308e-16),
    13: (0.0, -9.0247e-06, -2.5995e-08, 1.509e-10, -7.7954e-13, 0.0),
    16: (0.0, 1.5069e-05, -9.179e-08, 1.4508e-09, -1.7008e-11, 0.0),
    17: (0.0, 2.978e-06, -1.4257e-07, 1.413e-09, -1.6252e-11, 0.0),
    25: (0.0, -2.0173e-05, -3.2261e-07, 1.2161e-09, -9.145e-12, 0.0),
    26: (0.0, 1.8839e-05, -2.0129e-07, 1.1731e-09, -3.3367e-12, 0.0),
}  # fmt: skip


def rows(d9, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1500.0, 2.8, (1.77173, 49.2)),  # 1
        (23.051, 7.296, None),
        (53.179, 1.8, (1.83945, 42.7)),
        (25.233, 0.15, (1.53699, 41.7)),
        (27.823, 9.839, None),  # 5
        (-55.866, 1.7, (1.80831, 46.5)),
        (-195.709, 0.5, None),
        (70.182, 3.977, (2.00912, 29.1)),
        (-168.913, d9, None),
        (-134.85, 1.764, (1.57124, 56)),  # 10
        (-49.618, 0.9, None),
        (0.0, 0.8, None),  # 12: stop
        (25.397, 2.659, (1.74688, 49.3)),
        (14.66, 5.274, (1.49845, 81.5)),
        (157.123, d15, None),  # 15
        (42.875, 3.5, (1.48914, 70.3)),
        (-55.819, d17, None),
        (219.2, 0.9, (1.80831, 46.5)),
        (16.702, 2.376, (1.49845, 81.6)),
        (26.643, 0.85, None),  # 20
        (20.442, 6.088, (1.49845, 81.6)),
        (-27.471, 1.694, None),
        (119.522, 2.6, (1.43809, 95)),
        (-68.702, 2.193, None),
        (-46.491, 1.4, (1.77767, 47.1)),  # 25
        (41.49, d26, None),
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
