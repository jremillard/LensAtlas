"""US10942335B2/embodiment-4: wide-angle lens, 7 elements, 3.65 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.65 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.567, 0.509, (1.545, 56.1)),  # 1
    (5.805, 0.158, None),
    (0.0, 0.17, None),  # 3: stop
    (-14.254, 0.523, (1.53, 58)),
    (-2.403, -0.285, None),  # 5
    (0.0, 0.295, None),
    (194.932, 0.218, (1.584, 28.2)),
    (3.376, 0.231, None),
    (10.293, 0.468, (1.56, 45)),
    (191.939, 0.343, None),  # 10
    (-1.578, 0.889, (1.544, 56)),
    (-1.194, 0.01, None),
    (0.0, 0.352, (1.688, 18.7)),
    (4.53, 0.01, None),
    (1.514, 1.205, (1.534, 55.9)),  # 15
    (1.41, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.12332, 1.2844e-02, -5.1478e-02, 1.1007e-01, -1.2296e-01, 6.2458e-02, -1.1813e-02, 0.0, 0.0, 0.0),
    2: (21.758, -2.6969e-02, 1.6965e-02, -5.2566e-02, -3.0604e-03, 5.3519e-02, -2.7163e-02, 0.0, 0.0, 0.0),
    4: (-89.378, -4.6227e-02, 3.1363e-02, -2.3466e-01, 5.3832e-01, -6.3875e-01, 2.7262e-01, 0.0, 0.0, 0.0),
    5: (-62.788, -4.8516e-01, 1.4747e+00, -3.4424e+00, 4.3649e+00, -2.8852e+00, 7.6677e-01, 0.0, 0.0, 0.0),
    7: (-90.0, -1.4721e-01, 3.5601e-01, -6.0192e-01, -2.4847e-01, 1.4035e+00, -1.3315e+00, 4.1348e-01, 0.0, 0.0),
    8: (-52.801, -4.832e-02, 1.6823e-01, -3.1921e-01, 2.9094e-01, -1.4381e-01, 3.7001e-02, -3.9337e-03, 0.0, 0.0),
    9: (-90.0, -1.2534e-01, 1.7346e-01, -4.2238e-01, 4.8725e-01, -2.6676e-01, 7.0422e-02, -7.28e-03, 0.0, 0.0),
    10: (-90.0, -4.5964e-02, 1.1894e-01, -1.7886e-01, 1.4378e-01, -6.8172e-02, 1.6572e-02, -1.5468e-03, 0.0, 0.0),
    11: (-8.3731, -2.8599e-01, 5.0957e-01, -4.5478e-01, 3.2443e-01, -1.9519e-01, 8.3165e-02, -2.1953e-02, 3.1899e-03, -1.9513e-04),
    12: (-1.5184, -5.3372e-02, 3.661e-02, -2.65e-02, 1.6776e-02, -7.4319e-03, 2.9801e-03, -8.6879e-04, 1.3745e-04, -8.6891e-06),
    13: (0.0, 2.1452e-01, -1.7928e-01, 8.0556e-02, -2.2663e-02, 4.1492e-03, -5.173e-04, 4.4847e-05, -2.4999e-06, 6.5801e-08),
    14: (-18.332, 2.2367e-01, -1.9768e-01, 9.1386e-02, -2.6428e-02, 4.9455e-03, -5.9874e-04, 4.5282e-05, -1.9439e-06, 3.6136e-08),
    15: (-0.95658, -1.0292e-01, 3.2466e-02, -1.1077e-02, 2.6779e-03, -4.0283e-04, 3.7098e-05, -2.0444e-06, 6.2148e-08, -8.0457e-10),
    16: (-3.8798, -5.3907e-02, 2.4662e-02, -7.0617e-03, 1.2527e-03, -1.3993e-04, 9.86e-06, -4.256e-07, 1.0275e-08, -1.0625e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
