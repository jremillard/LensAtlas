"""US8908288B2/embodiment-5: miniature camera lens, 5 elements, 1.58 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.58 / 2.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.657, 0.305, (1.634, 23.8)),  # 1
    (1.826, 0.169, None),
    (0.0, -0.014, None),  # 3: stop
    (2.888, 0.369, (1.544, 55.9)),
    (-2.246, 0.081, None),  # 5
    (-2.35, 0.25, (1.634, 23.8)),
    (4.534, 0.071, None),
    (-2.473, 0.522, (1.544, 55.9)),
    (-0.509, 0.03, None),
    (0.944, 0.334, (1.544, 55.9)),  # 10
    (0.452, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.069, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.36291, 3.7017e-01, 4.6951e-01, -3.0455e+00, 1.3208e+01, -1.8504e+01, 0.0, 0.0),
    2: (-4.6181, 1.2741e+00, -3.8138e+00, 3.8161e+01, -1.1864e+02, 4.0189e+00, 0.0, 0.0),
    4: (-11.144, 2.9495e-01, -1.8373e+00, 1.2404e+01, -1.4936e+02, 0.0, 0.0, 0.0),
    5: (-15.447, -1.7894e+00, 1.3354e-02, -7.0453e+00, -8.3306e-01, 0.0, 0.0, 0.0),
    6: (-45.854, -3.1722e+00, 4.4804e+00, -3.6627e+01, 1.992e+02, -2.4787e+02, 0.0, 0.0),
    7: (-77.711, -1.0036e+00, 2.2964e+00, -4.3515e+00, 0.0, 0.0, 0.0, 0.0),
    8: (12.977, 5.9064e-01, -2.7316e+00, 1.5623e+01, -5.4635e+01, 1.0813e+02, -1.2243e+02, 6.1883e+01),
    9: (-1.7868, -4.1718e-01, -2.2298e-01, 2.569e+00, -4.6955e+00, 4.7456e+00, 1.5991e+01, -2.3784e+01),
    10: (-2.0138, -1.4541e+00, 2.5811e+00, -3.6644e+00, 3.6599e+00, -2.2811e+00, 8.3262e-01, -1.4041e-01),
    11: (-3.3898, -8.1809e-01, 1.4514e+00, -2.0519e+00, 1.8839e+00, -1.0285e+00, 2.9749e-01, -3.4701e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
