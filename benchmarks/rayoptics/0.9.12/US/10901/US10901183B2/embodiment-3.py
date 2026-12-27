"""US10901183B2/embodiment-3: miniature camera lens, 7 elements, 3.4 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.4 / 1.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.427, None),  # 1: stop
    (1.803, 0.597, (1.545, 56)),
    (59.277, 0.053, None),
    (1.893, 0.2, (1.669, 19.5)),
    (1.29, 0.489, None),  # 5
    (191.783, 0.337, (1.544, 56)),
    (-26.821, 0.049, None),
    (4.582, 0.211, (1.669, 19.5)),
    (3.953, 0.205, None),
    (-9.0, 0.568, (1.544, 56)),  # 10
    (-3.434, -0.2, None),
    (0.0, 0.222, None),
    (-24.727, 0.468, (1.511, 56.8)),
    (-26.044, 0.064, None),
    (1.117, 0.576, (1.544, 56)),  # 15
    (0.925, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.074681, 1.003e-02, -1.0336e-02, 3.382e-02, -4.5371e-02, 3.235e-02, -8.7302e-03, 0.0),
    3: (-90.0, 4.8037e-02, -2.282e-02, -1.2334e-02, 3.5294e-02, -2.2706e-02, 3.6251e-03, 0.0),
    4: (-3.4374, -4.9737e-02, 1.1321e-01, -2.065e-01, 2.2139e-01, -1.2731e-01, 2.6645e-02, 0.0),
    5: (-2.83, -1.5136e-02, 1.3744e-01, -2.4396e-01, 3.0569e-01, -2.0381e-01, 5.7214e-02, 0.0),
    6: (-90.0, -3.7981e-03, 1.8037e-02, -1.458e-01, 2.2794e-01, -1.6084e-01, 4.6316e-02, 0.0),
    7: (90.0, 5.412e-02, -2.0871e-01, 2.9233e-01, -3.6543e-01, 2.6926e-01, -7.7266e-02, 0.0),
    8: (-2.62, -4.7915e-02, -1.0881e-01, 6.1315e-03, 8.2075e-02, -2.3599e-01, 2.4449e-01, -7.964e-02),
    9: (-12.483, -8.6871e-02, 4.8874e-02, -7.9905e-02, -4.2645e-03, 5.3922e-02, -2.7784e-02, 4.42e-03),
    10: (-0.18802, -2.402e-01, 3.3092e-01, -2.807e-01, 1.4744e-01, -3.9775e-02, 4.1712e-03, 0.0),
    11: (0.090914, -3.9219e-01, 5.8536e-01, -6.1828e-01, 3.9443e-01, -1.3504e-01, 2.3135e-02, -1.5655e-03),
    13: (-60.355, 2.1055e-01, -1.8477e-01, 6.3078e-02, -1.0718e-02, 9.1284e-04, -3.1185e-05, 0.0),
    14: (-59.019, 2.7153e-01, -2.169e-01, 8.9186e-02, -2.2162e-02, 3.2851e-03, -2.7062e-04, 9.6008e-06),
    15: (-4.4794, -1.9039e-01, 1.0722e-01, -3.2281e-02, 5.7271e-03, -5.9452e-04, 3.3743e-05, -8.1962e-07),
    16: (-3.7169, -1.1602e-01, 5.0634e-02, -1.6334e-02, 3.2216e-03, -3.5034e-04, 1.9818e-05, -4.7028e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15}  # number: front surface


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
