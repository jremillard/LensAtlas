"""US9823442B2/embodiment-4: miniature camera lens, 5 elements, 4.693 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.693 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.486, None),  # 1: stop
    (2.77468258, 0.562, (1.565, 58)),
    (13.2288045, 0.555, None),
    (-3.624081739, 0.2, (1.607, 26.6)),
    (-7.747446898, 0.278, None),  # 5
    (4.108174199, 0.595, (1.65, 21.4)),
    (4.131698742, 0.313, None),
    (-8.775550267, 2.361, (1.565, 58)),
    (-1.172863664, 0.05, None),
    (5.08338981, 0.763, (1.583, 30.2)),  # 10
    (1.101583121, 0.7, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 1.001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.044495, 1.770618e-02, 2.575118e-03, 1.929772e-04, 3.220052e-04, -1.527726e-04, 5.581547e-05),
    3: (29.05047, 4.564485e-03, 2.435101e-03, -1.285928e-03, 1.219966e-03, -7.199035e-04, 1.598148e-04),
    4: (-17.08743, 1.166388e-02, 3.070658e-04, -4.2114e-04, -1.984925e-03, 4.581141e-04, 1.179239e-04),
    5: (-16.51166, -6.869575e-03, 1.304048e-02, -8.471562e-03, 5.265577e-04, 1.687305e-04, 7.135839e-05),
    6: (-23.30927, -6.312049e-02, -4.046285e-03, -3.825268e-03, -1.534905e-03, 1.681472e-03, -7.375863e-04),
    7: (-6.449644, -2.428319e-02, -5.32032e-03, 2.448948e-03, -3.191621e-04, -8.157777e-05, 1.814033e-05),
    8: (-28.49979, 1.049285e-02, 5.551861e-04, -9.034002e-04, 3.141751e-05, 5.079803e-05, -5.842088e-06),
    9: (-3.617599, -3.229665e-02, 3.705616e-03, -7.369997e-05, -8.168491e-05, 3.098931e-06, 1.928792e-06),
    10: (2.081337, -3.172029e-02, 1.494229e-03, -3.600019e-05, -5.232115e-05, 1.005404e-05, -6.284767e-07),
    11: (-4.943757, -1.279284e-02, 8.096052e-04, -7.565641e-05, -1.183852e-06, 5.770465e-07, -2.453599e-08),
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
