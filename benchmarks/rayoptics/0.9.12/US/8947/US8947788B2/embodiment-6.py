"""US8947788B2/embodiment-6: miniature camera lens, 7 elements, 5.2 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.2 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.217, None),  # 1: stop
    (2.67174, 0.26, (1.64, 23.3)),
    (2.13428, 0.112, None),
    (2.27362, 0.99, (1.535, 56.3)),
    (-12.6727, 0.31, None),  # 5
    (-8.1064, 0.469, (1.64, 23.3)),
    (9.3384, 0.312, None),
    (7.3332, 0.591, (1.544, 55.9)),
    (-8.577, 0.339, None),
    (-1.81181, 0.336, (1.64, 23.3)),  # 10
    (-2.1229, 0.05, None),
    (-96.5726, 0.537, (1.535, 56.3)),
    (-2.05204, 0.321, None),
    (-13.9656, 0.816, (1.535, 56.3)),
    (1.63324, 0.8, None),  # 15
    (0.0, 0.2, (1.516, 64.1)),
    (0.0, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.72391, 5.89055e-03, 8.37979e-03, -4.73178e-03, 7.13033e-05, 2.80938e-04, 0.0),
    3: (-7.93836, 3.41975e-03, 8.93246e-03, -6.05534e-03, 2.04663e-03, -3.6543e-04, 0.0),
    4: (-4.82263, -2.10063e-02, 3.05839e-02, -2.9662e-02, 1.11528e-02, 4.04056e-04, -1.51237e-03),
    5: (-1.0, -4.26244e-02, -3.44627e-03, 5.44796e-03, -9.89224e-03, 5.85395e-03, -1.38569e-03),
    6: (-17.8425, -8.41652e-02, 4.44625e-02, -3.06127e-02, 1.65974e-02, -5.09214e-03, 7.32908e-04),
    7: (-0.864883, -6.25474e-02, 3.26241e-02, -1.38002e-02, 3.84785e-03, -9.94127e-04, 1.58774e-04),
    8: (-1.0, -3.05721e-02, -9.61223e-03, 3.55155e-03, -1.18542e-03, -3.18188e-04, 1.48513e-04),
    9: (-20.0, 5.51924e-03, -2.07962e-02, 3.36547e-03, 1.61109e-04, 1.67176e-05, -2.23509e-05),
    10: (-1.88282, 1.08246e-01, -8.37136e-02, 4.27394e-02, -1.53714e-02, 3.5176e-03, -3.78145e-04),
    11: (-2.41793, 3.59674e-02, -2.74465e-02, 1.25947e-02, -3.96363e-03, 8.00038e-04, -6.72732e-05),
    12: (-1.0, -3.59634e-02, 1.37844e-02, -2.99095e-03, 3.49422e-04, -3.23093e-06, -3.04845e-06),
    13: (-7.1559, -6.25905e-03, 1.47369e-04, 3.98427e-03, -1.30964e-03, 1.63932e-04, -7.54823e-06),
    14: (-0.136813, -3.02949e-02, 2.65203e-03, 2.28052e-05, 2.98654e-05, 4.58361e-07, -4.77717e-07),
    15: (-6.59361, -1.97049e-02, 2.82468e-03, -3.50784e-04, 2.6461e-05, -1.30249e-06, 3.02317e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
