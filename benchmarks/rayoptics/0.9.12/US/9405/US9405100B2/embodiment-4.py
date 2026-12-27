"""US9405100B2/embodiment-4: miniature camera lens, 6 elements, 3.52 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.52 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (1.526, 0.434, (1.544, 55.9)),
    (5.319, 0.031, None),
    (3.101, 0.22, (1.64, 23.3)),
    (1.753, 0.267, None),  # 5
    (3.404, 0.428, (1.535, 56.3)),
    (5.205, 0.23, None),
    (-27.849, 0.466, (1.535, 56.3)),
    (-1.749, 0.251, None),
    (-0.973, 0.26, (1.64, 23.3)),  # 10
    (-1.226, 0.328, None),
    (1.86, 0.628, (1.544, 55.9)),
    (0.99, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.303, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27915, 2.4313e-04, 3.1291e-02, -5.6249e-02, -7.1236e-03, 1.7068e-01, -1.4769e-01, 0.0),
    3: (-24.936, -3.9606e-02, 1.589e-01, -1.7755e-01, -4.4157e-02, 7.5059e-02, -6.9236e-02, 0.0),
    4: (-27.594, -5.3828e-02, 1.6355e-01, -1.2411e-01, -1.8261e-01, 7.6292e-02, 2.7542e-02, 0.0),
    5: (-5.8473, 1.8334e-02, 1.1594e-01, 4.0035e-02, -2.8123e-01, 2.6344e-01, -4.5915e-02, 0.0),
    6: (-9.8578, -7.0035e-02, 2.1129e-02, -2.9e-02, 1.9761e-02, -2.5108e-05, 0.0, 0.0),
    7: (-2.1118, -9.1836e-02, -3.2061e-04, -8.2744e-02, 2.543e-02, 5.1347e-06, 0.0, 0.0),
    8: (-1.0, -1.0058e-01, -1.9692e-02, 1.7002e-02, -9.5874e-02, -3.294e-02, 2.01e-01, -1.0135e-01),
    9: (0.51039, -2.9673e-02, -2.4332e-02, 2.1407e-02, 5.2055e-02, -4.6551e-03, -1.0881e-02, 0.0),
    10: (-4.1329, -9.2923e-02, -3.4662e-02, 1.7437e-01, -7.6455e-02, -1.4777e-02, 9.5556e-03, -1.741e-03),
    11: (-0.702, 1.4126e-01, -5.1905e-02, 1.9044e-02, 1.3553e-02, -4.4324e-03, -4.5447e-03, 1.516e-03),
    12: (-26.121, -1.8872e-01, 9.2722e-02, -5.8075e-02, 3.2738e-02, -1.0149e-02, 1.5541e-03, -9.3289e-05),
    13: (-6.4224, -7.1095e-02, 2.9091e-02, -1.1727e-02, 3.4867e-03, -6.6684e-04, 6.9187e-05, -2.8417e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
