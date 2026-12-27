"""US9625680B2/embodiment-2: miniature camera lens, 5 elements, 2.88 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.88 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.113, None),  # 1: stop
    (1.201, 0.2, (1.639, 23.5)),
    (1.145, 0.096, None),
    (2.261, 0.521, (1.544, 55.9)),
    (-1.481, 0.03, None),  # 5
    (128.439, 0.24, (1.639, 23.5)),
    (2.481, 0.449, None),
    (-1.081, 0.46, (1.639, 23.5)),
    (-1.78, 0.03, None),
    (1.157, 0.759, (1.544, 55.9)),  # 10
    (1.256, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2865, 2.4356e-02, 4.0539e-02, -1.4487e+00, 1.8998e+00, -2.0658e+00, 0.0, 0.0),
    3: (-3.1534, 1.0301e-02, 7.6565e-02, -1.0913e+00, 5.7536e-01, -5.8373e-01, 0.0, 0.0),
    4: (-28.725, 1.5368e-01, -1.3089e-01, 7.1136e-02, 2.4317e-01, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-4.955, -2.8482e-01, 5.86e-01, -4.4498e+00, 2.5503e+01, -7.6148e+01, 1.1238e+02, -6.2644e+01),
    6: (-90.0, -1.8494e-01, 9.9357e-03, 2.068e-01, -1.1418e+00, 2.098e+00, -1.5004e+00, 0.0),
    7: (-7.0093, -5.4062e-02, -2.2308e-02, -5.1237e-01, 8.7748e-01, -6.3588e-01, 1.9554e-01, 0.0),
    8: (-12.092, -3.9329e-01, 2.4059e+00, -1.2621e+01, 3.998e+01, -7.3131e+01, 6.8489e+01, -2.5231e+01),
    9: (-1.1679, -1.2398e-01, 5.9533e-01, -2.5276e+00, 6.145e+00, -7.8188e+00, 4.8879e+00, -1.1801e+00),
    10: (-10.184, -3.6802e-02, -3.6827e-01, 4.0428e-01, 2.2169e-02, -3.0902e-01, 1.9448e-01, -3.9254e-02),
    11: (-1.102, -2.5288e-01, 7.1803e-02, 6.6063e-03, -1.267e-02, 3.3658e-03, -2.7585e-04, -7.8003e-06),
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
