"""US8810921B1/embodiment-5: miniature camera lens, 5 elements, 3.48 mm, f/2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.48 / 2.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.822, 0.343, (1.514, 56.8)),
    (1.818, 0.072, None),
    (1.873, 0.401, (1.486, 85.2)),
    (-102.237, 0.421, None),  # 5
    (-3.29, 0.323, (1.633, 23.4)),
    (80.098, 0.196, None),
    (-10.992, 0.846, (1.544, 55.9)),
    (-1.129, 0.397, None),
    (1.732, 0.35, (1.514, 56.8)),  # 10
    (0.745, 0.8, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.0622, 9.6757e-02, 2.891e-02, -6.0389e-01, 1.5325e+00, -2.1041e+00, 1.5344e+00, -5.5299e-01),
    3: (-7.8551, -6.038e-02, -1.9424e-01, 3.1024e-01, -9.1973e-01, 8.9022e-01, -2.99e-01, -1.0451e-01),
    4: (-4.7156, -1.2439e-01, -1.3884e-01, 1.1242e-01, -8.1382e-01, 7.5425e-01, -3.4386e-01, 2.142e-01),
    5: (50.0, -1.1557e-01, -1.3933e-01, 9.8773e-02, -4.4307e-01, 5.6433e-01, -2.1527e-01, 6.2571e-02),
    6: (4.4119, -2.4338e-01, -1.6453e-01, 3.581e-01, -6.1334e-01, 1.131e+00, -8.2482e-01, 2.0267e-01),
    7: (-1.0, -2.1353e-01, 2.0616e-01, -5.2517e-01, 7.3211e-01, -4.4861e-01, 1.1022e-01, -4.3787e-04),
    8: (32.644, -7.0398e-02, 3.8301e-01, -9.1927e-01, 1.0403e+00, -6.3041e-01, 1.9105e-01, -2.1302e-02),
    9: (-2.3159, -4.8988e-02, 9.6577e-02, -7.5536e-02, 1.0777e-02, 1.6809e-02, -8.8465e-03, 1.3604e-03),
    10: (-20.0, -1.3904e-01, 4.9289e-02, -1.595e-02, 4.834e-03, -8.7335e-04, 6.4566e-05, -5.7839e-07),
    11: (-3.6647, -1.1781e-01, 5.3874e-02, -1.8541e-02, 4.1562e-03, -5.8134e-04, 4.5959e-05, -1.5589e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
