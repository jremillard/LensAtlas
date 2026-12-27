"""US11215798B2/embodiment-7: miniature camera lens, 6 elements, 3.71 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.71 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.087, 0.878, (1.525, 58.1)),
    (-5.679, 0.085, None),
    (0.0, -0.055, None),
    (5.81, 0.15, (1.679, 18.4)),  # 5
    (3.099, 0.309, None),
    (4.933, 0.18, (1.679, 18.4)),
    (4.009, 0.246, None),
    (-3.443, 0.296, (1.679, 18.4)),
    (-2.704, 0.105, None),  # 10
    (1.542, 0.314, (1.562, 44.6)),
    (1.398, 0.48, None),
    (2.814, 0.607, (1.544, 56)),
    (1.465, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-7.6376, 5.4787e-02, -4.9341e-02, -4.8127e-01, 2.129e+00, -4.5598e+00, 4.7228e+00, -1.9074e+00, 0.0, 0.0),
    3: (-24.578, -1.4855e-01, -1.4496e-01, 8.0611e-01, -2.5979e+00, 5.281e+00, -5.4718e+00, 2.1868e+00, 0.0, 0.0),
    5: (-53.584, 9.1149e-02, 1.7402e-01, -1.436e+00, 3.3863e+00, -3.2494e+00, 1.1537e+00, 0.0, 0.0, 0.0),
    6: (-5.6143, 1.1624e-01, 3.4257e-01, -1.705e+00, 3.2058e+00, -2.6959e+00, 8.9358e-01, 0.0, 0.0, 0.0),
    7: (8.1745, -2.3834e-01, -3.7007e-01, 2.046e+00, -3.9968e+00, 3.6833e+00, -1.2547e+00, 0.0, 0.0, 0.0),
    8: (1.5754, -4.3388e-02, -9.4347e-01, 2.6861e+00, -4.0359e+00, 3.1619e+00, -1.0756e+00, 1.1068e-01, 0.0, 0.0),
    9: (2.5683, 8.1402e-01, -2.0134e+00, 2.9474e+00, -2.5631e+00, 9.696e-01, -2.9465e-03, -5.6337e-02, 0.0, 0.0),
    10: (-70.083, 5.2875e-01, -1.5508e+00, 2.4115e+00, -2.2816e+00, 1.2285e+00, -3.4702e-01, 4.4397e-02, -1.8947e-03, 0.0),
    11: (-0.63689, 1.2459e-01, -8.8033e-01, 1.6732e+00, -2.267e+00, 2.0145e+00, -1.1329e+00, 3.8488e-01, -7.128e-02, 5.4723e-03),
    12: (-14.145, 1.7108e-01, -2.3113e-01, 5.271e-02, 4.8024e-02, -3.9503e-02, 1.3373e-02, -2.4533e-03, 2.3768e-04, -9.4866e-06),
    13: (-0.59193, -4.1473e-01, 2.2624e-01, -7.7966e-02, 2.6306e-02, -8.3982e-03, 1.8815e-03, -2.5169e-04, 1.7869e-05, -5.1639e-07),
    14: (-1.0016, -3.754e-01, 2.5386e-01, -1.4545e-01, 5.8206e-02, -1.4598e-02, 2.0799e-03, -1.3647e-04, 4.311e-07, 2.5832e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
