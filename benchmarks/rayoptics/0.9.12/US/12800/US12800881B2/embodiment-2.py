"""US12800881B2/embodiment-2: wide-angle lens, 6 elements, 3.27 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.27 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.9884, 0.974, (1.594, 26)),  # 1
    (32.7547, 2.172, None),
    (0.0, 0.107, None),  # 3: stop
    (180.5349, 1.195, (1.526, 56)),
    (-3.0825, 0.05, None),  # 5
    (-4.5549, 0.715, (1.616, 23.5)),
    (-18.797, 0.377, None),
    (35.9452, 2.241, (1.535, 56)),
    (6.4092, 0.084, None),
    (3.7847, 2.5, (1.535, 56)),  # 10
    (-2.7179, -1.559, None),
    (0.0, 1.609, None),
    (3.0448, 1.162, (1.616, 23.5)),
    (1.694, 2.686, None),
    (0.0, 0.4, (1.508, 64.2)),  # 15
    (0.0, 0.118, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.663527, 3.37552e-02, -5.88635e-03, 9.47694e-04, -1.08627e-04, 8.18835e-06, -3.58425e-07, 6.93695e-09),
    2: (-90.0, 3.80937e-02, -3.3613e-03, 1.52078e-04, 1.11266e-04, -1.05932e-05, -5.27553e-07, 0.0),
    4: (-90.0, 2.83311e-03, -2.49598e-03, 1.19604e-03, -7.27641e-04, 0.0, 0.0, 0.0),
    5: (-3.23038, -2.20294e-02, 1.05833e-02, -8.86108e-03, 2.38296e-03, -2.64144e-04, 0.0, 0.0),
    6: (-17.0704, -4.87829e-02, 2.0535e-02, -1.00484e-02, 2.21161e-03, -1.36832e-04, 0.0, 0.0),
    7: (-71.0763, -2.48939e-02, 9.4998e-03, -1.93242e-03, 2.68066e-04, -1.59384e-05, 0.0, 0.0),
    8: (83.3976, -1.73115e-02, 5.14504e-03, -7.42874e-04, 5.32669e-05, -1.53932e-06, 0.0, 0.0),
    9: (2.40118, -9.72736e-02, 2.87986e-02, -5.84929e-03, 7.72038e-04, -6.45003e-05, 3.07466e-06, -6.40818e-08),
    10: (-1.01716, -7.98991e-02, 2.4763e-02, -4.79228e-03, 5.92324e-04, -4.59599e-05, 2.02396e-06, -3.80713e-08),
    11: (-0.51578, 2.57387e-02, -5.304e-03, 1.02433e-03, -1.334e-04, 1.08399e-05, -4.94817e-07, 9.97015e-09),
    13: (-1.44139, -7.63955e-03, 7.0577e-04, -2.05674e-04, 3.28793e-05, -3.80118e-06, 2.54019e-07, -6.68308e-09),
    14: (-3.40741, 4.21582e-03, -9.05249e-04, 4.43685e-05, 3.60116e-07, -2.75953e-07, 2.14314e-08, -5.85887e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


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
