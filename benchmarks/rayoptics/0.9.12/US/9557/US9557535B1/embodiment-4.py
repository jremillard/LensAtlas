"""US9557535B1/embodiment-4: miniature camera lens, 5 elements, 2.77 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.77 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.43, 0.289, (1.544, 55.9)),  # 1
    (-8.328, 0.13, None),
    (0.0, -0.1, None),  # 3: stop
    (2.203, 0.386, (1.544, 55.9)),
    (3.918, 0.279, None),  # 5
    (-10.828, 0.281, (1.639, 23.5)),
    (3.235, 0.074, None),
    (5.039, 1.192, (1.544, 55.9)),
    (-0.795, 0.23, None),
    (24.613, 0.364, (1.544, 55.9)),  # 10
    (0.767, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (6.2457, -6.4092e-03, 1.4197e-01, 1.7108e-01, -8.1458e-01, 1.1226e+00, -5.1314e-01, 0.0),
    2: (-83.983, 2.3786e-01, 1.9352e-01, -8.8723e-01, 2.8901e+00, -4.8815e+00, 4.0944e+00, 0.0),
    4: (-21.892, 4.0565e-01, -2.3253e-01, -5.1548e-01, 1.6152e+00, -1.5552e+00, 0.0, 0.0),
    5: (-11.312, -3.1235e-01, 9.4763e-02, -3.9859e-01, -7.0929e-02, 1.0598e-01, 0.0, 0.0),
    6: (-12.458, -6.7412e-01, 4.851e-01, -1.1822e+00, 9.9863e-01, 2.13e-01, 0.0, 0.0),
    7: (-68.642, -2.5494e-01, 1.0683e-01, 3.2614e-01, -6.1982e-01, 3.7189e-01, 0.0, 0.0),
    8: (19.619, -6.7706e-02, 1.8297e-01, -3.4156e-01, 8.2954e-01, -1.4648e+00, 1.2585e+00, -4.2627e-01),
    9: (-4.6478, -3.2271e-01, 6.6808e-01, -9.2915e-01, 8.9581e-01, -4.1587e-01, 7.0266e-02, 0.0),
    10: (-34.021, -2.4056e-01, 6.3696e-02, 5.8724e-02, -7.5306e-02, 4.4538e-02, -1.276e-02, 1.3836e-03),
    11: (-4.9897, -1.6197e-01, 9.9118e-02, -4.0654e-02, 7.6499e-03, 3.4843e-04, -3.9183e-04, 4.5509e-05),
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
