"""US8964308B2/embodiment-6: miniature camera lens, 5 elements, 3.75 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.75 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.105, None),  # 1: stop
    (2.574, 0.98, (1.565, 58)),
    (-3.022, 0.042, None),
    (4.074, 0.23, (1.64, 23.3)),
    (1.635, 0.488, None),  # 5
    (-8.797, 0.474, (1.544, 55.9)),
    (-2.376, 0.275, None),
    (-0.831, 0.288, (1.64, 23.3)),
    (-1.038, 0.041, None),
    (2.426, 1.196, (1.544, 55.9)),  # 10
    (1.502, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68741, -2.1093e-02, -8.6546e-03, -2.3588e-02, -1.6377e-02, 6.9756e-02, -6.004e-02, 0.0),
    3: (-12.927, -9.3989e-02, 8.6393e-02, -8.2388e-02, -1.0504e-02, 2.658e-02, -7.2912e-03, 0.0),
    4: (-58.663, -9.5962e-02, 1.2302e-01, 4.75e-03, -1.2047e-01, 4.993e-02, 4.0711e-03, 0.0),
    5: (-7.5406, -1.2656e-02, 1.5729e-03, 1.6174e-01, -2.5646e-01, 1.6011e-01, -4.3749e-02, 0.0),
    6: (-23.711, -7.1568e-02, -4.1632e-02, 4.6122e-03, 1.1784e-02, 1.4734e-02, 6.0069e-02, -4.7295e-02),
    7: (2.0783, -2.1091e-02, -2.859e-02, 2.3489e-02, 3.157e-02, -3.0253e-03, -7.5129e-05, -8.1514e-04),
    8: (-3.7948, -5.5449e-02, -1.5747e-02, 1.1964e-01, -4.7588e-02, -7.3243e-03, 2.745e-03, 7.5837e-04),
    9: (-0.78991, 1.5423e-01, -4.1442e-02, 2e-02, 9.3439e-03, -3.2197e-03, -2.5865e-03, 7.8274e-04),
    10: (-39.736, -1.2747e-01, 6.7716e-02, -4.1144e-02, 2.098e-02, -5.8996e-03, 8.2331e-04, -4.5463e-05),
    11: (-7.3465, -4.5932e-02, 1.9403e-02, -8.0358e-03, 2.2378e-03, -3.9023e-04, 3.6985e-05, -1.4264e-06),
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
