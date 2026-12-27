"""US9804359B2/example-4: miniature camera lens, 6 elements, 5.25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.25 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.803, 0.603, (1.5346, 56.1)),  # 1: stop
    (68.05, 0.035, None),
    (14.055, 0.239, (1.6355, 23.9)),
    (3.132, 0.365, None),
    (3.353, 0.276, (1.5346, 56.1)),  # 5
    (3.065, 0.066, None),
    (22.643, 1.457, (1.5346, 56.1)),
    (-4.192, 0.407, None),
    (-102.11, 0.918, (1.6355, 23.9)),
    (51.413, 0.227, None),  # 10
    (-5.045, 0.598, (1.5346, 56.1)),
    (4.252, 0.14, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.593, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.51e-03, 1.569e-02, -2.478e-02, 1.018e-02, 7.283e-03, -5.553e-03, -7.502e-04),
    2: (0.0, 1.956e-01, -4.863e-01, 5.796e-01, -3.685e-01, 1.009e-01, 2.645e-03, -6.085e-03),
    3: (0.0, 2.044e-01, -5.045e-01, 6.015e-01, -3.343e-01, 4.369e-02, 3.047e-02, -8.225e-03),
    4: (0.0, 5.406e-02, -1.035e-01, 1.506e-01, -6.187e-02, -4.653e-03, 4.647e-03, 3.855e-03),
    5: (0.0, -1.078e-01, -5.276e-02, 5.994e-02, -5.894e-02, 5.489e-02, -4.051e-02, 1.299e-02),
    6: (0.0, -9.474e-02, -1.903e-02, -9.105e-04, 1.656e-02, -1.3e-02, 1.987e-03, 1.594e-03),
    7: (0.0, 3.512e-03, 2.295e-02, -2.536e-02, 1.002e-02, -2.174e-04, 3.246e-04, -2.636e-04),
    8: (0.0, -3.967e-02, 3.052e-02, -1.543e-02, 6.986e-03, -4.283e-04, -6.357e-04, 1.352e-04),
    9: (0.0, -8.058e-02, 6.933e-03, -8.491e-03, 9.376e-04, 1.056e-03, -4.552e-04, 6.504e-05),
    10: (0.0, -4.023e-03, -1.187e-02, 1.613e-03, 2.357e-05, 4.827e-07, -6.75e-09, -1.476e-07),
    11: (0.0, -1.169e-02, 1.625e-03, 5.718e-05, 7.718e-06, -3.251e-06, 1.582e-07, -1.603e-09),
    12: (0.0, -5.721e-02, 1.191e-02, -1.294e-03, 5.632e-05, -4.273e-07, 3.294e-08, -5.101e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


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
