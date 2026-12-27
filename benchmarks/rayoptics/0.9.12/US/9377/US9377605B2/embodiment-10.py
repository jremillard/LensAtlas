"""US9377605B2/embodiment-10: wide-angle lens, 6 elements, 2.37 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.37 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4564, 0.28, (1.633, 23.6)),  # 1
    (1.2088, 0.36, None),
    (0.0, 0.001, None),  # 3: stop
    (8.719, 0.52, (1.546, 55.9)),
    (-2.2155, 0.07, None),  # 5
    (-21.9448, 0.28, (1.607, 26.6)),
    (3.7988, 0.08, None),
    (4.3178, 0.42, (1.546, 55.9)),
    (4.0199, 0.16, None),
    (-12.8593, 0.9, (1.546, 55.9)),  # 10
    (-0.7501, 0.03, None),
    (1.6155, 0.49, (1.633, 23.6)),
    (0.6356, 0.41, None),
    (0.0, 0.21, (1.517, 64)),
    (0.0, 0.65, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.75, 2.2657e-01, 9.8238e-02, 7.1093e-02, 2.1943e-01, -2.9077e-01, 4.823e-01, 0.0, 0.0),
    2: (-5.2811, 6.7812e-01, -1.9647e-02, 3.2461e-01, 5.0957e+00, -1.2947e+01, 2.1066e+01, 0.0, 0.0),
    4: (-90.0, -6.623e-02, 9.0505e-01, -1.3848e+01, 9.5688e+01, -3.3263e+02, 4.485e+02, 0.0, 0.0),
    5: (-5.0705, -4.0083e-01, 1.062e-01, -1.3334e-01, -7.798e-01, -6.74e-01, 1.2968e-01, 0.0, 0.0),
    6: (90.0, -3.573e-01, 3.1322e-01, -5.1435e-01, 4.7447e-01, -1.2694e+00, 4.4296e-01, 0.0, 0.0),
    7: (-29.7447, -1.2411e-01, 1.1921e-01, 1.5403e-02, -2.2539e-01, 1.8761e-01, -6.3128e-02, 0.0, 0.0),
    8: (-90.0, -1.2766e-01, 1.1535e-01, -3.2095e-02, 2.4423e-02, -4.6993e-02, 1.9552e-02, 0.0, 0.0),
    9: (-88.0072, -1.402e-01, 5.9572e-02, -6.1393e-02, -1.1828e-02, 3.1236e-02, -7.7048e-03, 0.0, 0.0),
    10: (16.8133, -4.4308e-02, 1.3845e-02, -2.0256e-02, -1.9961e-02, 1.1319e-02, 1.0077e-02, -5.1092e-03, 0.0),
    11: (-2.7529, -1.2598e-01, 4.2435e-02, 5.9256e-06, -5.0418e-03, 7.4289e-04, 1.6426e-03, -1.2961e-04, 0.0),
    12: (-9.3934, -1.0446e-01, 2.9846e-02, -4.1302e-02, 3.1394e-02, -5.3408e-03, -8.7836e-03, 5.4437e-03, -9.876e-04),
    13: (-3.9914, -1.1757e-01, 5.2044e-02, -1.7345e-02, 2.2571e-03, 4.3815e-04, -2.1561e-04, 3.0977e-05, -1.6411e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
