"""US9880373B2/embodiment-8: miniature camera lens, 5 elements, 5.02 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.02 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (1.531, 0.799, (1.544, 56)),
    (-23.299, 0.139, None),
    (-4.118, 0.24, (1.639, 23.5)),
    (57.216, 0.173, None),  # 5
    (-4.555, 0.32, (1.639, 23.5)),
    (-5.05, 0.648, None),
    (-100.0, 1.033, (1.514, 56.8)),
    (3.478, 0.206, None),
    (4.742, 1.034, (1.583, 30.2)),  # 10
    (4.794, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5922, 5.0432e-02, 2.6725e-02, -5.0624e-02, 5.996e-02, -3.0597e-02, 0.0, 0.0),
    3: (7.9633, 4.6729e-02, -4.7605e-02, -5.0337e-02, 3.8367e-02, 1.1333e-02, 0.0, 0.0),
    4: (-39.316, 7.9589e-02, -2.8671e-01, 4.2219e-01, -6.4266e-01, 6.7787e-01, -2.606e-01, 0.0),
    5: (-77.274, 4.692e-02, -3.9498e-01, 1.1603e-01, 4.6847e-01, -5.2927e-01, 1.6656e-01, 0.0),
    6: (0.0, -1.1093e-01, 1.3481e-01, -1.3013e+00, 3.5233e+00, -3.7789e+00, 1.4062e+00, 1.4135e-03),
    7: (0.0, 1.9534e-02, 4.4514e-02, -8.2746e-02, 6.6141e-01, -7.94e-01, 2.89e-01, -6.5683e-04),
    8: (1.0, -3.1196e-02, -3.2862e-02, 3.9984e-02, -2.0078e-02, 5.312e-03, -5.8444e-04, 8.003e-06),
    9: (-22.251, 1.8761e-02, -4.404e-02, 2.6969e-02, -9.3748e-03, 1.8064e-03, -1.8625e-04, 8.2384e-06),
    10: (-1.4014, -4.7342e-02, -1.2419e-02, 1.5608e-02, -5.8447e-03, 1.0199e-03, -7.4234e-05, 1.1288e-06),
    11: (0.0, -2.82e-02, -1.4623e-02, 9.278e-03, -2.5139e-03, 3.6311e-04, -2.6422e-05, 7.5482e-07),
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
