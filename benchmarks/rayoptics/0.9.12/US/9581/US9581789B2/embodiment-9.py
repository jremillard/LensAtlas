"""US9581789B2/embodiment-9: miniature camera lens, 5 elements, 5.39 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.39 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.398, 0.729, (1.544, 55.9)),  # 1
    (-11.374, -0.034, None),
    (0.0, 0.084, None),  # 3: stop
    (-13.137, 0.3, (1.639, 23.5)),
    (2.805, 0.435, None),  # 5
    (61.197, 0.35, (1.639, 23.5)),
    (-9.25, 0.096, None),
    (-25.691, 0.35, (1.544, 55.9)),
    (6.847, 1.205, None),
    (-2.826, 0.471, (1.535, 55.7)),  # 10
    (-12.041, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.6187, 2.4927e-01, -2.3306e-01, 2.5288e-01, -2.153e-01, 1.0315e-01, -5.3022e-02),
    2: (10.013, -1.9672e-01, 8.1586e-01, -1.7076e+00, 1.7882e+00, -9.9628e-01, 2.3004e-01),
    4: (69.603, -2.3111e-01, 1.2256e+00, -2.7139e+00, 3.3943e+00, -2.2632e+00, 6.5698e-01),
    5: (8.6872, -1.1715e-01, 5.5172e-01, -1.1053e+00, 1.2425e+00, -3.2075e-01, -1.6104e-01),
    6: (-24.36, -1.3244e-01, 2.4396e-01, -6.4785e-01, 1.332e+00, -7.3696e-01, 0.0),
    7: (80.367, -2.8444e-01, 4.1139e-01, -8.6588e-01, 2.0179e+00, -1.1727e+00, 0.0),
    8: (10.918, -3.5567e-01, 4.2007e-01, -1.171e+00, 3.7082e+00, -4.1488e+00, 1.5364e+00),
    9: (-8.3513, -3.7359e-02, 5.5524e-02, -7.1449e-03, 2.425e-01, -3.3161e-01, 1.1961e-01),
    10: (1.3784, -1.0085e-01, 1.139e-01, -1.4142e-01, 1.0234e-01, -3.1498e-02, 3.5206e-03),
    11: (-75.487, -1.1199e-01, 7.4741e-02, -6.3162e-02, 3.0262e-02, -7.5352e-03, 7.8482e-04),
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
