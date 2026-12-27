"""US9983388B2/embodiment-5: miniature camera lens, 5 elements, 3.884 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.884 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.38226368, 12.984, (1.565, 58)),  # 1
    (2.998391198, 22.335, None),
    (0.0, -1.66, None),  # 3: stop
    (6.49544328, 3.093, (1.565, 58)),
    (-15.46796309, 3.346, None),  # 5
    (99.53716286, 0.93, (1.661, 20.4)),
    (3.320710846, 0.237, None),
    (4.266314191, 3.965, (1.565, 58)),
    (-5.317921619, 0.05, None),
    (7.009271613, 3.185, (1.565, 58)),  # 10
    (8.541425803, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9889168, 1.666425e-07, -8.854554e-08, -4.56711e-10, 1.859631e-12),
    2: (-0.8300269, -3.567694e-04, -6.642581e-06, -1.333566e-07, -1.859452e-09),
    4: (-0.2027484, 3.87224e-06, -8.725164e-07, 1.981682e-09, 5.133473e-10),
    5: (-5.296646, 7.06519e-04, -2.512365e-05, 6.773139e-07, -8.093223e-09),
    6: (-50.0, -3.448654e-03, 3.146599e-05, -6.008749e-06, 3.831177e-07),
    7: (-2.961067, -3.929386e-04, 6.546139e-05, -1.932822e-06, -6.406132e-08),
    8: (-4.585496, 4.084031e-04, -1.760242e-05, 8.755692e-06, -4.187668e-07),
    9: (-1.249347, -3.302934e-04, 5.352995e-05, -6.812375e-06, 4.957019e-07),
    10: (-4.241599, 1.503803e-03, 5.122319e-05, -1.195085e-05, 8.240801e-07),
    11: (1.150565, -2.48075e-03, -4.583746e-04, -2.020556e-05, 5.698941e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
