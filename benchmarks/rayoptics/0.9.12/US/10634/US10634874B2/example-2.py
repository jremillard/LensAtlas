"""US10634874B2/example-2: zoom lens, 24 elements, 8.09 to 186.97 mm, f/1.87 to 3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.09, 1.87, 0.95, 50.96, 10.66, 35.23),
    2: (59.71, 1.87, 44.77, 2.5, 14.46, 36.08),
    3: (186.97, 3.0, 53.31, 2.23, 1.22, 41.05),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.0273724e-07, 2.7307824e-11, -7.3425543e-14, 1.6502042e-16, -2.2720607e-19, 1.967071e-22, -1.0191553e-25, 2.8430201e-29, -3.2498244e-33),
    13: (0.0, 4.6625688e-06, -1.4780983e-08, 2.2859284e-10, -7.0454738e-12, 1.5874656e-13, -1.9160039e-15, 1.2380204e-17, -4.0775921e-20, 5.3708373e-23),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-174.7858, 2.0, (1.85026, 32.35)),  # 1
        (227.3024, 2.4601, None),
        (300.0679, 9.0908, (1.43387, 95.18)),
        (-212.9319, 0.12, None),
        (325.5049, 8.1638, (1.437, 95.1)),  # 5
        (-220.6288, 8.64, None),
        (148.8907, 8.114, (1.43387, 95.18)),
        (-476.772, 0.12, None),
        (129.7069, 9.6933, (1.437, 95.1)),
        (-254.7477, 0.6, None),  # 10
        (58.3491, 4.8717, (1.76385, 48.49)),
        (94.5804, d12, None),
        (76.0439, 0.9, (2.0509, 26.94)),
        (14.6177, 5.4703, None),
        (-46.8489, 0.745, (1.816, 46.62)),  # 15
        (144.7209, 6.0061, (1.85896, 22.73)),
        (-13.7156, 0.7349, (1.95375, 32.32)),
        (290.5042, 0.3426, None),
        (38.2754, 3.0176, (1.78472, 25.68)),
        (-79.8457, 0.7448, (1.7725, 49.6)),  # 20
        (461.6169, d21, None),
        (-28.525, 0.745, (1.8515, 40.78)),
        (69.6887, 1.6485, (1.98613, 16.48)),
        (-307.3528, d24, None),
        (0.0, 1.9433, None),  # 25: stop
        (-372.2727, 3.9538, (1.58267, 46.42)),
        (-37.9499, 0.12, None),
        (260.6396, 3.6095, (1.61293, 37)),
        (-103.981, 0.12, None),
        (56.5504, 5.609, (1.51633, 64.14)),  # 30
        (-45.323, 0.9, (1.95375, 32.32)),
        (-796.3832, d32, None),
        (3908.5091, 3.1934, (1.6727, 32.1)),
        (-52.0742, 3.3455, None),
        (45.541, 5.7622, (1.48749, 70.24)),  # 35
        (-45.5577, 0.9, (1.95375, 32.32)),
        (35.667, 1.2777, None),
        (41.2999, 7.4416, (1.53775, 74.7)),
        (-26.8351, 1.1358, (1.8707, 40.73)),
        (-67.5322, 1.2004, None),  # 40
        (73.8935, 7.6133, (1.54814, 45.78)),
        (-45.5621, 0.2, None),
        (0.0, 1.0, (1.5278, 58.67)),
        (0.0, 5.4189, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 45
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.0241, None),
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
