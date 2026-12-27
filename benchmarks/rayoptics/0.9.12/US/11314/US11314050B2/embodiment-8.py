"""US11314050B2/embodiment-8: miniature camera lens, 8 elements, 5.67 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.67 / 1.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.534, None),  # 1: stop
    (3.428, 0.883, (1.545, 56.1)),
    (16.214, 0.035, None),
    (3.6, 0.31, (1.669, 19.5)),
    (2.86, 0.397, None),  # 5
    (6.292, 0.32, (1.669, 19.5)),
    (5.929, 0.037, None),
    (0.0, 0.188, None),
    (9.244, 0.34, (1.669, 19.5)),
    (8.608, 0.096, None),  # 10
    (50.195, 1.164, (1.544, 56)),
    (-4.848, 0.193, None),
    (-1.74, 0.378, (1.669, 19.5)),
    (-2.191, 0.035, None),
    (1.984, 0.555, (1.544, 56)),  # 15
    (2.572, 1.02, None),
    (3.415, 0.51, (1.545, 56.1)),
    (1.942, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.581, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.7305, 4.9471e-03, 1.9867e-03, -2.0137e-03, 1.0166e-03, -2.8845e-04, 4.1534e-05, -2.6336e-06, 0.0, 0.0),
    3: (0.0, -2.1364e-02, 1.2095e-02, -6.0456e-03, 2.4414e-03, -6.8271e-04, 1.0587e-04, -6.6604e-06, 0.0, 0.0),
    4: (-1.2625, -3.0922e-02, 3.5897e-03, -2.7015e-03, 3.0576e-03, -1.3247e-03, 2.5267e-04, -1.6042e-05, 0.0, 0.0),
    5: (0.2194, -1.9983e-02, -1.3527e-02, 7.2857e-03, -2.7942e-03, 8.2538e-04, -2.1391e-04, 2.825e-05, 0.0, 0.0),
    6: (1.4551, -2.02e-02, 2.5809e-03, -5.5344e-03, 1.4978e-03, 8.4562e-05, -1.7155e-04, 3.1195e-05, 0.0, 0.0),
    7: (-0.31361, -3.4239e-02, 1.2158e-02, -1.3972e-02, 7.9503e-03, -2.1414e-03, 2.4448e-04, -9.3062e-06, 0.0, 0.0),
    9: (0.0, -3.7301e-02, 1.3115e-02, -1.8395e-02, 1.0897e-02, -1.7033e-03, -6.8261e-04, 2.8286e-04, -3.1526e-05, 0.0),
    10: (5.5358, -3.5065e-02, 3.4172e-02, -4.087e-02, 2.7491e-02, -1.058e-02, 2.2669e-03, -2.4481e-04, 9.7038e-06, 0.0),
    11: (0.0, -2.4897e-02, 3.6747e-02, -3.658e-02, 2.003e-02, -5.5609e-03, 1.4281e-04, 3.3305e-04, -7.8024e-05, 5.5633e-06),
    12: (-0.049658, -4.05e-02, 1.3341e-02, -1.4145e-03, -2.2885e-03, 1.4981e-03, -4.1206e-04, 5.244e-05, -2.3456e-06, -4.2338e-09),
    13: (-1.0, 7.2719e-02, -6.9643e-02, 5.8201e-02, -3.3615e-02, 1.3105e-02, -3.2313e-03, 4.7217e-04, -3.6496e-05, 1.0955e-06),
    14: (-1.0, 3.6045e-02, -3.6883e-02, 3.102e-02, -1.6529e-02, 5.8302e-03, -1.3177e-03, 1.8481e-04, -1.4816e-05, 5.2183e-07),
    15: (-1.0, -4.9892e-02, 1.5818e-02, -7.59e-03, 2.1914e-03, -4.355e-04, 6.2691e-05, -6.4685e-06, 4.2414e-07, -1.2584e-08),
    16: (-1.0, -3.6695e-03, -3.51e-03, -8.2471e-04, 5.5081e-04, -1.1744e-04, 1.3489e-05, -8.8149e-07, 3.0153e-08, -4.0331e-10),
    17: (-1.0, -9.985e-02, 2.3121e-02, -3.8552e-03, 5.5559e-04, -6.6598e-05, 5.9463e-06, -3.5648e-07, 1.2545e-08, -1.9301e-10),
    18: (-1.0, -1.0842e-01, 3.1129e-02, -7.4738e-03, 1.3379e-03, -1.6973e-04, 1.4443e-05, -7.6824e-07, 2.2828e-08, -2.8775e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
