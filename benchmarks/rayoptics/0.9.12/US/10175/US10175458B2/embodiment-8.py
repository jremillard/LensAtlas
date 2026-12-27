"""US10175458B2/embodiment-8: miniature camera lens, 5 elements, 8.83 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.83 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.555, None),  # 1: stop
    (2.136, 1.075, (1.545, 56.1)),
    (-10.895, 0.084, None),
    (-3.033, 0.355, (1.639, 23.3)),
    (2.255, 0.111, None),  # 5
    (1.617, 0.898, (1.66, 20.4)),
    (8.356, 0.379, None),
    (-1.817, 0.35, (1.639, 23.3)),
    (-2.488, 0.344, None),
    (-28.665, 0.514, (1.544, 56)),  # 10
    (-200.0, 3.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.432, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.020528, -8.7993e-03, -4.6072e-05, -1.3934e-03, 2.555e-04, -1.5166e-04, 0.0),
    3: (10.434, 1.5432e-02, 6.2667e-02, -9.3342e-02, 5.1031e-02, -1.3238e-02, 1.3631e-03),
    4: (-0.2348, 1.9414e-01, -1.1315e-01, 2.9973e-02, 3.0548e-04, -2.2009e-03, 3.9534e-04),
    5: (-0.29718, -2.9079e-03, 1.7896e-01, -3.7379e-01, 3.4535e-01, -1.4606e-01, 2.2411e-02),
    6: (-0.18572, -1.9104e-01, 2.7912e-01, -3.6288e-01, 2.6191e-01, -8.7966e-02, 1.0371e-02),
    7: (8.7135, -5.7164e-02, 6.6398e-02, -5.5562e-02, -1.8819e-02, 4.7549e-02, -1.5576e-02),
    8: (-0.21694, 1.1527e-01, 1.4243e-01, -2.4169e-01, 1.2417e-01, -4.0644e-03, -1.1066e-02),
    9: (-0.57329, 1.0059e-01, 1.1973e-01, -1.5515e-01, 7.0816e-02, -2.1504e-03, -3.7241e-03),
    10: (22.602, -1.1476e-01, 5.2411e-02, -4.7973e-02, 2.1339e-02, -6.1352e-03, 2.4853e-03),
    11: (-90.0, -9.2745e-02, 2.5361e-02, -9.2753e-03, -2.6999e-03, 3.1453e-03, -7.7407e-04),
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
