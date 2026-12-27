"""US10852514B2/embodiment-1: miniature camera lens, 5 elements, 3.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.7 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.335, None),  # 1: stop
    (1.39, 0.559, (1.518, 63.5)),
    (7.996, 0.141, None),
    (0.0, 0.2, (1.66, 20.4)),
    (5.259, 0.163, None),  # 5
    (0.0, 0.186, None),
    (-19.714, 0.389, (1.568, 46)),
    (-33.214, 0.401, None),
    (0.0, 0.476, (1.556, 57.5)),
    (-2.388, 0.946, None),  # 10
    (-4.064, 0.356, (1.556, 57.5)),
    (2.308, 0.2, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.73331, 3.167e-02, 1.5558e-02, 2.4855e-02, -1.3695e-01, 2.087e-01, -1.2902e-01, 0.0, 0.0, 0.0),
    3: (24.442, -5.9185e-02, -1.134e-02, 2.1578e-01, -5.4983e-01, 5.5714e-01, -2.3746e-01, 0.0, 0.0, 0.0),
    4: (0.0, -6.1589e-02, 2.5396e-01, -1.2795e-01, -2.0899e-01, 3.9941e-01, -1.8011e-01, 0.0, 0.0, 0.0),
    5: (30.717, -2.8947e-02, 1.9202e-01, 1.7314e-01, -8.7599e-01, 1.1527e+00, -4.747e-01, 0.0, 0.0, 0.0),
    7: (-99.0, -2.3454e-01, 1.4663e-01, -4.1852e-01, 6.1467e-01, -6.5168e-01, 2.1733e-01, 0.0, 0.0, 0.0),
    8: (-48.081, -2.0281e-01, -5.6855e-02, 3.9775e-01, -1.0916e+00, 1.4799e+00, -1.0515e+00, 3.0552e-01, 0.0, 0.0),
    9: (0.0, -9.348e-02, -1.2294e-01, 2.3077e-01, -4.8937e-01, 6.5216e-01, -5.5952e-01, 3.0542e-01, -9.1719e-02, 1.117e-02),
    10: (-8.1664, -9.3615e-02, 1.1489e-02, -1.1111e-01, 2.6351e-01, -3.4807e-01, 2.6795e-01, -1.1315e-01, 2.4122e-02, -2.0184e-03),
    11: (-3.3195, -2.2778e-01, 1.0118e-01, 1.3226e-02, -2.6243e-02, 1.0805e-02, -2.3536e-03, 2.9513e-04, -2.0132e-05, 5.8049e-07),
    12: (-12.596, -1.0111e-01, 4.1261e-02, -9.334e-03, 7.6097e-04, 2.1307e-04, -8.9554e-05, 1.5231e-05, -1.281e-06, 4.2806e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
