"""US11662551B2/embodiment-9: miniature camera lens, 4 elements, 2.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.074, None),  # 1: stop
    (2.877, 0.99, (1.639, 23.5)),
    (16.263, 0.037, None),
    (0.0, 0.278, None),
    (1.882, 0.308, (1.639, 23.5)),  # 5
    (2.159, 0.362, None),
    (-1.693, 0.561, (1.639, 23.5)),
    (-1.034, 0.025, None),
    (1.102, 0.455, (1.639, 23.5)),
    (0.765, 0.7, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-91.0, 4.0583e-01, -1.7338e+00, 5.7624e+00, -1.3296e+01, 1.8965e+01, -1.4894e+01, 4.8942e+00, 0.0, 0.0),
    3: (-1.0, -1.5843e-01, -1.1178e-02, 5.5219e-02, -9.5718e-02, 2.3511e-01, -2.9093e-01, 1.3105e-01, 0.0, 0.0),
    5: (-1.0, -2.2043e-01, -1.2233e-01, -1.7282e+00, 8.8233e+00, -2.5672e+01, 4.4158e+01, -4.3036e+01, 2.1989e+01, -4.5766e+00),
    6: (-1.0, 5.4948e-02, -4.5173e-01, 4.6281e-02, 1.2246e+00, -2.9423e+00, 3.5126e+00, -2.3623e+00, 8.4933e-01, -1.256e-01),
    7: (-1.96517, 4.0683e-01, -6.7892e-01, 8.6181e-01, -1.7179e-01, -7.7729e-01, 5.3285e-01, 1.5092e-01, -2.195e-01, 5.0276e-02),
    8: (-2.0, 1.0402e-01, -4.4571e-01, 1.8552e+00, -4.9037e+00, 7.9281e+00, -7.6605e+00, 4.2986e+00, -1.2811e+00, 1.5574e-01),
    9: (-2.0, -3.9442e-01, 1.6296e-01, -1.1473e-02, -2.8894e-02, 3.928e-03, 1.1314e-02, -6.7672e-03, 1.5374e-03, -1.2885e-04),
    10: (-2.0, -6.5853e-01, 6.5064e-01, -5.794e-01, 3.9954e-01, -1.9869e-01, 6.7168e-02, -1.4468e-02, 1.7788e-03, -9.4549e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
