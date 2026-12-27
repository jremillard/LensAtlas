"""US9864172B1/embodiment-1: wide-angle lens, 5 elements, 1.12 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 300.0
STOP = 4
EPD = 1.12 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (69.188, 0.653, (1.535, 56)),
    (1.065, 1.791, None),
    (0.0, 0.01, None),  # 4: stop
    (1.268, 1.017, (1.535, 56)),  # 5
    (-0.853, 0.046, None),
    (-1.801, 0.316, (1.642, 22.4)),
    (1.933, 0.042, None),
    (1.926, 0.965, (1.535, 56)),
    (-1.953, 0.048, None),  # 10
    (2.024, 0.431, (1.642, 22.4)),
    (1.048, 0.297, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (242.59, 6.0253e-02, -1.829e-02, 2.977e-03, -2.0734e-04),
    3: (-0.34734, 9.2402e-02, 1.4165e-01, -1.2175e-01, 3.6467e-02),
    5: (-2.9136, 4.8468e-02, -6.4485e-03, -2.8874e-01, -9.9823e-01),
    6: (-5.5156, -7.2766e-01, 2.1581e+00, -5.112e+00, 3.5195e+00),
    7: (-2.3576, -3.2049e-01, 1.1582e+00, -2.5652e+00, 1.7189e-01),
    8: (-24.314, -1.4152e-02, 2.076e-01, 2.2991e-02, -1.8744e-01),
    9: (0.11467, -1.182e-02, -1.2497e-01, 2.4505e-01, -1.6142e-01),
    10: (-1.8722, -5.7877e-02, -4.1638e-02, -1.5628e-01, 8.1595e-02),
    11: (-28.959, -2.2387e-01, -5.0757e-01, 2.4595e-01, -6.1202e-02),
    12: (-4.4879, -2.2713e-01, 2.3273e-02, 4.3301e-02, -1.5811e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
