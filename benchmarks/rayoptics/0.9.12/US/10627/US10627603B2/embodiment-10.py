"""US10627603B2/embodiment-10: miniature camera lens, 6 elements, 8.21 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.21 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.618, 0.657, (1.535, 56.3)),  # 1
    (2.313, 0.349, None),
    (0.0, 0.05, None),  # 3: stop
    (2.273, 0.766, (1.544, 55.9)),
    (-1223.079, 0.115, None),  # 5
    (4.164, 0.24, (1.688, 18.7)),
    (2.297, 2.489, None),
    (-13.555, 0.474, (1.688, 18.7)),
    (-8.717, 0.088, None),
    (3.083, 0.514, (1.544, 55.9)),  # 10
    (2.108, 0.557, None),
    (3.645, 0.486, (1.529, 45.4)),
    (3.412, 0.5, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 1.111, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.68013, -1.0518e-02, 3.929e-04, -1.9244e-04, -6.277e-05, 1.6947e-06, 0.0, 0.0),
    2: (-2.9865, -1.6621e-02, 1.7109e-03, -2.193e-03, 4.3657e-04, -2.6796e-05, 0.0, 0.0),
    4: (-0.66932, -1.3965e-02, 1.1602e-02, -6.4967e-03, 2.5792e-03, -5.0968e-04, 3.99e-05, 0.0),
    5: (-90.0, 3.1755e-02, -7.0822e-03, 2.1596e-03, -4.4917e-04, 4.3216e-04, -1.0549e-04, 0.0),
    6: (-21.495, 8.1593e-03, -2.2077e-02, 1.1554e-02, -2.8881e-03, 6.7859e-04, -1.014e-04, 0.0),
    7: (-2.0477, -3.3532e-02, 6.7424e-03, 9.6748e-04, 1.4354e-04, -3.161e-05, 0.0, 0.0),
    8: (41.718, 1.2133e-02, -6.0619e-04, -8.4285e-04, 3.8381e-05, 3.9131e-05, 0.0, 0.0),
    9: (-88.933, -3.7659e-02, 3.2447e-02, -1.6408e-02, 4.5853e-03, -7.8647e-04, 7.5684e-05, -2.0569e-06),
    10: (-3.3496, -8.1481e-02, 2.8807e-02, -1.0477e-02, 2.1083e-03, -2.6996e-04, 1.3807e-05, 1.543e-06),
    11: (-3.0076, -4.8019e-02, 1.1967e-02, -1.9841e-03, -2.4862e-04, 1.308e-04, -1.8751e-05, 7.983e-07),
    12: (-0.60391, -9.2224e-02, 2.9448e-02, -6.9722e-03, 9.1197e-04, -7.8541e-05, 2.269e-06, -9.1186e-08),
    13: (-11.733, -5.9199e-02, 1.645e-02, -3.5297e-03, 4.1657e-04, -2.8975e-05, 2.0785e-06, -1.1343e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
