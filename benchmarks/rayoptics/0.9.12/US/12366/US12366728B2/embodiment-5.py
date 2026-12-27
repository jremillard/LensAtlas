"""US12366728B2/embodiment-5: wide-angle lens, 5 elements, 1.279 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.279 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-26.264, 0.23, (1.535, 55.79)),  # 1
    (0.897, 0.523, None),
    (1.044, 0.632, (1.66, 20.1)),
    (1.653, 0.248, None),
    (0.0, 0.106, None),  # 5: stop
    (3.451, 0.76, (1.535, 55.79)),
    (-1.198, 0.05, None),
    (10.819, 0.311, (1.66, 20.4)),
    (5.215, 0.404, None),
    (1.098, 0.629, (1.535, 55.79)),  # 10
    (1.742, 0.308, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.362, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (98.88, 7.835e-02, -6.319e-02, 4.828e-02, -2.705e-02, 1.063e-02, -2.84e-03, 4.896e-04, -4.895e-05, 2.147e-06),
    2: (-1.723, 4.757e-02, -9.301e-02, 1.407e-01, -2.928e-01, 5.141e-01, -5.014e-01, 2.639e-01, -7.215e-02, 8.145e-03),
    3: (-0.3549, -1.151e-01, 9.276e-02, -4.479e-01, 1.695e+00, -2.505e+00, 1.857e+00, -5.758e-01, 0.0, 0.0),
    4: (2.183, 2.572e-01, -6.786e-01, 1.58e+01, -1.05e+02, 4.379e+02, -9.969e+02, 1.011e+03, 0.0, 0.0),
    6: (8.781, -4.442e-02, -2.59e-01, 2.453e-01, 1.488e-01, -1.136e+00, 1.226e+00, 0.0, 0.0, 0.0),
    7: (0.6413, -4.689e-01, -2.939e-01, 2.974e+00, -7.331e+00, 8.254e+00, -2.898e+00, -8.463e-01, 0.0, 0.0),
    8: (99.0, -3.661e-01, -5.885e-01, 1.766e+00, -1.696e+00, -3.195e+00, 8.292e+00, -4.734e+00, 0.0, 0.0),
    9: (-99.0, -6.708e-02, -2.094e-01, 5.37e-01, -7.231e-01, 5.523e-01, -1.673e-01, 0.0, 0.0, 0.0),
    10: (-4.615, -2.834e-02, -9.813e-02, 1.648e-01, -1.599e-01, 1.148e-01, -6.13e-02, 2.13e-02, -4.088e-03, 3.237e-04),
    11: (-3.521, -4.979e-02, -9.394e-02, 1.264e-01, -8.681e-02, 4.291e-02, -1.584e-02, 3.855e-03, -5.222e-04, 2.915e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
