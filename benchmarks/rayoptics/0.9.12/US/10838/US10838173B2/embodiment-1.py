"""US10838173B2/embodiment-1: miniature camera lens, 7 elements, 5.46 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 5.46 / 1.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.531, None),  # 1
    (2.732, 0.772, (1.545, 56)),
    (11.342, 0.142, None),
    (0.0, -0.025, None),  # 4: stop
    (4.83, 0.23, (1.671, 19.5)),  # 5
    (3.196, 0.287, None),
    (7.725, 0.56, (1.544, 55.9)),
    (103.478, 0.425, None),
    (-39.943, 0.767, (1.639, 23.5)),
    (-36.127, 0.303, None),  # 10
    (-3.759, 0.591, (1.544, 55.9)),
    (-1.854, 0.05, None),
    (5.142, 0.529, (1.681, 18.7)),
    (3.263, 0.944, None),
    (4.735, 0.36, (1.535, 55.8)),  # 15
    (1.795, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.398, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.030113, -5.3978e-04, -3.0328e-04, -1.3271e-03, 3.2016e-03, -3.8378e-03, 2.4197e-03, -8.5832e-04, 1.581e-04, -1.1853e-05),
    3: (-46.218, -2.707e-02, 3.1436e-02, -2.78e-02, 1.3481e-02, -1.6864e-03, -2.1084e-03, 1.3535e-03, -3.3921e-04, 3.2332e-05),
    5: (-90.0, 1.7804e-02, -9.2522e-02, 1.8533e-01, -2.4662e-01, 2.1688e-01, -1.2313e-01, 4.3414e-02, -8.6171e-03, 7.3347e-04),
    6: (-25.753, 3.4249e-02, -7.1974e-02, 1.0733e-01, -1.2048e-01, 8.4836e-02, -3.1622e-02, 3.35e-03, 1.4127e-03, -3.5176e-04),
    7: (-21.44, -1.8868e-02, 3.0101e-02, -1.0974e-01, 2.0662e-01, -2.5025e-01, 1.9019e-01, -8.72e-02, 2.2153e-02, -2.3975e-03),
    8: (-90.0, -2.7132e-02, -1.1859e-03, -6.5399e-03, 1.0989e-02, -1.6128e-02, 1.4207e-02, -6.8672e-03, 1.7368e-03, -1.8617e-04),
    9: (90.0, -4.5124e-02, 4.8001e-03, -2.1044e-03, -2.8103e-02, 5.1834e-02, -4.6609e-02, 2.356e-02, -6.3629e-03, 7.0883e-04),
    10: (89.503, -3.9298e-02, 2.627e-03, 2.0546e-02, -3.5301e-02, 2.5774e-02, -1.0734e-02, 2.7341e-03, -4.1042e-04, 2.836e-05),
    11: (0.33419, -2.1363e-02, 2.1403e-02, 1.3604e-02, -2.6587e-02, 1.2459e-02, -1.2561e-03, -6.6568e-04, 2.0609e-04, -1.7139e-05),
    12: (-1.2939, 1.2635e-02, -8.614e-03, 1.1879e-02, -7.8164e-03, 1.4145e-03, 7.2744e-04, -3.8422e-04, 6.5205e-05, -3.8425e-06),
    13: (-2.7531, -1.8667e-02, -1.0177e-02, 5.5276e-03, -3.9003e-03, 1.8581e-03, -4.9793e-04, 6.7088e-05, -3.6095e-06, 2.2197e-08),
    14: (-5.9372, -2.9216e-02, 7.6262e-03, -5.6132e-03, 2.5021e-03, -6.5088e-04, 1.0372e-04, -1.0058e-05, 5.5114e-07, -1.3235e-08),
    15: (-50.499, -1.2663e-01, 5.1234e-02, -1.9332e-02, 5.6231e-03, -1.0469e-03, 1.2048e-04, -8.3461e-06, 3.2037e-07, -5.2525e-09),
    16: (-7.6533, -6.9496e-02, 2.6276e-02, -8.4222e-03, 1.9162e-03, -2.8868e-04, 2.7936e-05, -1.6592e-06, 5.4511e-08, -7.4822e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
