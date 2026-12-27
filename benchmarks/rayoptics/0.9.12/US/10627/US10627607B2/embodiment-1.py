"""US10627607B2/embodiment-1: miniature camera lens, 8 elements, 2.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-169.354, 1.053, (1.5441, 56.09)),  # 1
    (4.435, 3.531, None),
    (-6.685, 2.466, (1.65038, 21.52)),
    (-12.773, 0.174, None),
    (-12.163, 1.102, (1.63493, 23.89)),  # 5
    (-6.863, 0.1, None),
    (2.489, 1.672, (1.58916, 60.62)),
    (22.542, 0.442, None),
    (0.0, 0.243, None),  # 9: stop
    (74.86, 0.867, (1.5441, 56.09)),  # 10
    (-1.78, 0.032, None),
    (-1.603, 0.351, (1.65038, 21.52)),
    (-23.738, 0.202, None),
    (4.814, 1.161, (1.5348, 55.71)),
    (-3.102, 0.05, None),  # 15
    (4.076, 0.608, (1.5348, 55.71)),
    (1.395, 0.38, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-50.0, 4.9075e-03, -2.4337e-04, 5.8947e-06, -7.3743e-08, 4.1134e-10),
    2: (-0.7526, 6.2251e-03, 4.2033e-04, -5.0664e-05, -7.7521e-07, 9.7448e-08),
    3: (-0.0933, 2.0702e-04, 3.064e-05, 0.0, 0.0, 0.0),
    4: (-2.2349, 2.5333e-04, -1.2369e-05, 0.0, 0.0, 0.0),
    5: (5.1206, 3.1982e-04, 1.4825e-05, 0.0, 0.0, 0.0),
    6: (-6.7171, 2.6897e-04, -9.0331e-05, 8.5121e-06, 0.0, 0.0),
    7: (-0.1789, 2.2581e-03, 1.2438e-04, -6.0488e-05, -1.2451e-05, 0.0),
    8: (30.0, 9.508e-04, -1.9251e-03, 3.9541e-04, -2.5147e-05, 0.0),
    10: (0.0, -1.6576e-02, -8.413e-03, -2.0135e-02, 2.3319e-02, 0.0),
    11: (0.9155, -9.4017e-03, -2.1367e-03, -3.4035e-02, 1.9877e-02, 0.0),
    12: (0.7023, 3.3154e-02, -2.1176e-03, -3.8762e-03, 1.1644e-02, 0.0),
    13: (-34.4763, -2.9331e-02, 1.7747e-02, -1.171e-03, -4.8e-04, 0.0),
    14: (0.1725, -2.7785e-02, -4.4581e-03, 1.0923e-03, -7.7426e-05, 0.0),
    15: (-38.6336, 1.7406e-02, -1.3688e-02, 1.6565e-03, -2.2333e-07, 0.0),
    16: (0.5652, -8.2047e-02, 3.6388e-03, 1.4591e-03, -1.3443e-04, 0.0),
    17: (-6.866, -2.9415e-02, 2.7519e-03, -1.2674e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
