"""US10649179B2/embodiment-8: wide-angle lens, 6 elements, 1.88 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.88 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.476, 0.27, (1.515, 56.5)),  # 1
    (1.169, 0.194, None),
    (1.147, 0.439, (1.594, 30.6)),
    (2.817, 0.434, None),
    (0.0, -0.023, None),  # 5: stop
    (4.101, 0.461, (1.545, 56.1)),
    (-3.285, 0.122, None),
    (7.441, 0.516, (1.545, 56.1)),
    (-1.753, 0.513, None),
    (-0.416, 0.27, (1.66, 20.4)),  # 10
    (-0.791, 0.03, None),
    (0.857, 0.777, (1.545, 56.1)),
    (2.498, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.53, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 8.5285e-02, -3.4356e-02, 1.0315e-02, -1.7161e-03, 1.3478e-04, 0.0, 0.0),
    2: (-1.264, -1.9304e-01, 6.0825e-02, 4.9625e-03, -3.9752e-03, 1.1003e-03, 0.0, 0.0),
    3: (-0.0080159, -1.8637e-01, -1.1823e-01, 2.8365e-01, -2.2452e-01, 0.0, 0.0, 0.0),
    4: (9.0, 2.6401e-01, -6.1124e-02, 6.5121e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-21.883, 1.0061e-01, 1.5096e-02, -1.3154e-01, 0.0, 0.0, 0.0, 0.0),
    7: (15.378, -1.8186e-01, 9.8873e-02, -9.5487e-02, 2.6658e-01, 0.0, 0.0, 0.0),
    8: (-73.367, -1.8761e-01, -9.3138e-02, 3.7932e-01, -1.6983e+00, 3.5907e+00, -2.1278e+00, 0.0),
    9: (-7.0948, -2.4552e-01, -6.2528e-02, 1.2662e-01, -2.9908e-01, 5.0605e-01, 0.0, 0.0),
    10: (-3.1074, -9.5066e-01, 2.5406e+00, -4.0713e+00, 4.1646e+00, -2.3664e+00, 5.1631e-01, 0.0),
    11: (-4.3393, -5.2242e-01, 1.1418e+00, -9.5468e-01, 4.1119e-01, -8.9487e-02, 6.2496e-03, 4.2209e-04),
    12: (-7.946, -4.5292e-03, -1.1352e-03, 1.2702e-03, -3.8439e-03, 1.5957e-03, -2.4469e-04, 1.3086e-05),
    13: (-1.6994, -1.001e-01, 7.182e-02, -3.3321e-02, 8.5617e-03, -1.2525e-03, 9.5527e-05, -2.9035e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
