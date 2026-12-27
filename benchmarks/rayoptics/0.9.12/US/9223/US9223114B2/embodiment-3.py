"""US9223114B2/embodiment-3: wide-angle lens, 5 elements, 2.24 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.24 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.087, None),  # 1: stop
    (1.321, 0.2, (1.634, 23.8)),
    (1.068, 0.059, None),
    (1.633, 0.458, (1.544, 55.9)),
    (-16.156, 0.073, None),  # 5
    (2.545, 0.242, (1.634, 23.8)),
    (2.866, 0.309, None),
    (-1.109, 0.551, (1.544, 55.9)),
    (-0.605, 0.03, None),
    (1.563, 0.433, (1.634, 23.8)),  # 10
    (0.668, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.6363, -1.264e-01, 1.7724e+00, -1.5884e+01, 6.5505e+01, -1.345e+02, 1.0646e+02, 0.0),
    3: (-3.0313, -1.9354e-01, 5.7402e-01, -5.2979e+00, 1.7251e+01, -3.45e+01, 3.3121e+01, 0.0),
    4: (-9.3484, 6.5019e-02, -6.4875e-01, 3.0692e+00, -1.8048e+01, 4.7554e+01, -3.8037e+01, 0.0),
    5: (-1.0, -7.8642e-01, -1.8498e+00, 2.738e+01, -1.4026e+02, 3.8816e+02, -5.2947e+02, 2.7979e+02),
    6: (-24.36, -8.5403e-01, 7.0473e-01, -3.4275e+00, 1.4626e+01, -1.5789e+01, 4.6959e-01, 1.833e+00),
    7: (-9.5284, -1.5992e-01, -3.6516e-01, 1.8321e+00, -3.432e+00, 4.6443e+00, -3.8526e+00, 1.1591e+00),
    8: (-1.6909, 6.9984e-02, -5.2422e-01, 2.55e+00, -3.2255e+00, 1.4508e+00, 3.2858e-01, -4.4618e-01),
    9: (-1.6634, 2.2081e-01, -1.3391e+00, 2.9991e+00, -4.1581e+00, 4.3751e+00, -2.5737e+00, 5.7891e-01),
    10: (-1.4574, -2.825e-01, 2.0098e-01, -1.0425e-01, 3.4983e-02, -8.6239e-03, 2.0607e-03, -3.5258e-04),
    11: (-5.0308, -9.9311e-02, 5.3256e-02, -2.1846e-02, 4.393e-03, -8.2704e-05, -1.2577e-04, 1.4203e-05),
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
