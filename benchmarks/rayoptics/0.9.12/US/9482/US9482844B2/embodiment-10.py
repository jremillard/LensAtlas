"""US9482844B2/embodiment-10: miniature camera lens, 5 elements, 3.76 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.76 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.334, None),  # 1: stop
    (1.402, 0.633, (1.544, 55.9)),
    (15.563, 0.03, None),
    (11.047, 0.25, (1.639, 23.5)),
    (2.563, 0.349, None),  # 5
    (18.373, 0.26, (1.639, 23.5)),
    (14.878, 0.336, None),
    (-4.568, 0.643, (1.544, 55.9)),
    (-1.29, 0.569, None),
    (-21.039, 0.322, (1.544, 55.9)),  # 10
    (1.496, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.287, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.2039, 1.9047e-01, -9.0453e-02, 1.5325e-01, -3.4586e-01, 4.9613e-01, -2.7585e-01, 0.0),
    3: (83.188, -2.9674e-01, 1.0468e+00, -1.6318e+00, 1.4468e+00, -1.1081e+00, 4.3784e-01, 0.0),
    4: (-76.21, -3.4885e-01, 1.4228e+00, -2.6638e+00, 3.3134e+00, -2.9818e+00, 1.2262e+00, 0.0),
    5: (-12.084, -2.3087e-02, 5.3438e-01, -1.1724e+00, 2.1108e+00, -2.2345e+00, 1.061e+00, 0.0),
    6: (-93.234, -2.613e-01, 3.4606e-02, 7.7821e-02, -2.6496e-01, 6.2434e-01, -3.6078e-01, 0.0),
    7: (-97.081, -1.7829e-01, -9.2419e-03, 9.2797e-02, -1.293e-01, 2.0617e-01, -9.41e-02, 0.0),
    8: (6.5162, 2.2195e-02, -1.7825e-02, -1.8026e-02, 7.5121e-02, -5.3691e-02, 1.4046e-02, -1.1628e-03),
    9: (-6.1993, -2.0718e-01, 2.9375e-01, -3.1188e-01, 2.5013e-01, -1.1487e-01, 2.6579e-02, -2.4417e-03),
    10: (-15.001, -2.6035e-01, 1.9659e-01, -1.0158e-01, 3.5846e-02, -7.5778e-03, 8.5433e-04, -3.9516e-05),
    11: (-9.1931, -1.3385e-01, 7.7089e-02, -3.2512e-02, 8.6901e-03, -1.4319e-03, 1.3097e-04, -4.9582e-06),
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
# From surface 11, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
