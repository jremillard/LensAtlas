"""US9733456B1/embodiment-3: miniature camera lens, 6 elements, 6.243 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.243 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (6.861800494, 0.819, (1.545, 55.96)),
    (26.0750228, 0.0, None),
    (0.0, 0.661, None),
    (13.38042125, 0.375, (1.642, 22.46)),  # 5
    (7.604168391, 0.145, None),
    (24.66644995, 0.78, (1.545, 55.96)),
    (9.44546002, 0.173, None),
    (4.993161069, 0.965, (1.545, 55.96)),
    (56.76302558, 0.812, None),  # 10
    (-5.175988773, 1.6, (1.545, 55.96)),
    (-1.625979393, 0.1, None),
    (3.208479053, 0.912, (1.642, 22.46)),
    (1.344247505, 1.609, None),
    (0.0, 0.5, (1.517, 64.13)),  # 15
    (0.0, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-8.805439, 9.269461e-03, -1.646973e-02, 1.638828e-02, -9.731866e-03, 3.256951e-03, -5.745934e-04, 4.089073e-05, 1.181645e-09),
    3: (0.0, -7.149682e-03, -2.144051e-04, -8.46096e-04, 4.813929e-04, -1.943082e-04, 3.934966e-05, -3.521111e-06, 0.0),
    5: (0.0, -8.2724e-03, -1.06792e-02, 4.699742e-03, -9.840021e-04, -1.172324e-05, 3.46085e-05, -4.114112e-06, 0.0),
    6: (-13.70321, 8.003298e-03, -1.205608e-02, 4.71397e-03, -1.066801e-03, 1.385547e-04, -9.985287e-06, 3.119271e-07, 0.0),
    7: (0.0, 3.820054e-03, 4.594167e-04, -1.615837e-03, 6.560362e-04, -1.309431e-04, 1.240721e-05, -4.354248e-07, 0.0),
    8: (0.0, -2.531024e-02, 5.247673e-03, -9.207436e-04, 2.32992e-05, 1.460799e-05, -2.252131e-06, 1.117241e-07, 0.0),
    9: (-0.299692, -2.093327e-02, 3.104471e-03, -8.22619e-04, 1.523567e-04, -2.174704e-05, 1.886275e-06, -6.448841e-08, 0.0),
    10: (0.0, -7.727053e-03, 1.768008e-03, -8.370854e-04, 1.715564e-04, -2.107546e-05, 1.438701e-06, -3.924088e-08, 0.0),
    11: (0.7709248, -1.566374e-02, 2.538287e-03, -1.865344e-05, -1.231975e-04, 2.668968e-05, -2.099908e-06, 5.734914e-08, 0.0),
    12: (-1.357559, 2.128162e-02, -9.31913e-03, 2.25582e-03, -3.711861e-04, 3.781232e-05, -2.008446e-06, 4.21948e-08, 0.0),
    13: (-19.91639, 9.127226e-03, -2.175068e-03, 2.548977e-04, -2.137165e-05, 1.125297e-06, -3.238499e-08, 3.831654e-10, 0.0),
    14: (-4.292484, 2.151371e-05, -2.3569e-04, 1.233838e-05, -2.689281e-07, 1.305001e-09, 2.383668e-11, -1.745325e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
