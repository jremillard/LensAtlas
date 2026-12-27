"""US8717688B2/embodiment-1: miniature camera lens, 5 elements, 3.04 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.04 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.132, None),  # 1: stop
    (1.362, 0.511, (1.544, 55.9)),
    (325.338, 0.218, None),
    (-1.286, 0.252, (1.64, 23.3)),
    (-3.36, 0.133, None),  # 5
    (2.03, 0.325, (1.544, 55.9)),
    (-40.316, 0.409, None),
    (-0.968, 0.327, (1.544, 55.9)),
    (-1.154, 0.233, None),
    (1.532, 0.558, (1.535, 56.3)),  # 10
    (1.038, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.328, 2.2511e-02, 1.8294e-01, -1.2247e+00, 2.9496e+00, -4.0863e+00, 1.3267e+00),
    3: (-1.0, -1.3282e-01, -2.765e-01, 2.7559e-01, -1.4279e+00, 2.204e+00, -1.1185e+00),
    4: (-2.1432, 6.0044e-02, 8.16e-02, -7.1508e-01, 9.5105e-01, 7.3476e-01, -7.7139e-01),
    5: (4.0807, 3.7575e-03, 5.7773e-01, -8.3978e-01, -7.9688e-02, 1.7537e+00, -1.2358e+00),
    6: (-11.12, -2.1144e-01, 4.3259e-01, -1.6824e+00, 4.1298e+00, -7.1344e+00, 4.1876e+00),
    7: (-20.0, -7.8272e-02, -3.622e-01, 1.1927e+00, -1.8874e+00, 9.6507e-01, 4.6798e-02),
    8: (-1.3297, 6.0388e-03, -4.1092e-01, 5.2337e-01, 9.5559e-01, -1.4911e+00, 5.0431e-01),
    9: (-2.727, -3.1369e-01, 5.5034e-01, -9.7581e-01, 1.3898e+00, -9.0385e-01, 2.0468e-01),
    10: (-16.956, -1.7264e-01, -1.5042e-04, 9.1191e-02, -8.8919e-02, 3.4931e-02, -4.7059e-03),
    11: (-4.848, -1.6786e-01, 1.3013e-01, -8.3338e-02, 3.209e-02, -7.1485e-03, 6.898e-04),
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
