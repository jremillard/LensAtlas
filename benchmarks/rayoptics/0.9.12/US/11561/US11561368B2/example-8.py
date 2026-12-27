"""US11561368B2/example-8: miniature camera lens, 9 elements, 5.6 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.6 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.29, 0.45, (1.5443, 55.9)),  # 1: stop
    (2.221, 0.08, None),
    (2.369, 0.563, (1.5443, 55.9)),
    (42.646, 0.029, None),
    (7.158, 0.226, (1.6707, 19.2)),  # 5
    (3.4, 0.469, None),
    (20.489, 0.303, (1.5443, 55.9)),
    (37.188, 0.155, None),
    (211.354, 0.335, (1.5443, 55.9)),
    (16.257, 0.088, None),  # 10
    (95.751, 0.409, (1.5443, 55.9)),
    (-13.996, 0.461, None),
    (77.77, 0.518, (1.5443, 55.9)),
    (-3.7, 0.029, None),
    (11.659, 0.493, (1.6707, 19.2)),  # 15
    (6.22, 0.52, None),
    (5.863, 0.6, (1.5443, 55.9)),
    (1.941, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.691, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.019, -9.101e-04, 7.233e-03, -8.889e-03, 7.077e-03, -3.517e-03, 7.965e-04, -7.407e-05),
    2: (-2.688, -2.873e-02, -8.245e-03, -1.967e-04, 1.157e-03, -3.091e-04, 6.393e-04, -2.097e-04),
    3: (-0.06136, -4.816e-02, -1.31e-02, 2.045e-03, 5.717e-04, 1.769e-03, -3.218e-04, -3.555e-05),
    4: (0.0, 4.726e-03, -8.984e-03, 1.071e-03, 3.646e-03, -1.969e-03, 2.833e-04, 1.117e-04),
    5: (-15.02, 1.245e-03, 7.935e-03, -8.697e-03, 4.848e-03, -3.348e-03, 1.76e-03, -3.316e-04),
    6: (-1.8, -1.892e-03, 1.249e-02, -6.589e-03, -1.46e-04, 1.246e-03, 3.616e-04, -2.645e-04),
    7: (111.8, -2.526e-02, -1.432e-02, 7.659e-03, -4.188e-03, -1.003e-03, 1.554e-03, -2.603e-04),
    8: (0.0, -3.629e-02, -1.099e-02, 1.526e-03, -1.757e-03, 6.81e-04, 6.765e-05, 2.386e-05),
    9: (-1349.0, -3.659e-02, -1.877e-02, 1.234e-02, -3.765e-03, -1.336e-03, 1.409e-03, -2.991e-04),
    10: (0.0, -5.184e-02, -1.304e-02, 2.992e-03, -4.071e-04, 6.014e-04, -1.435e-04, 1.585e-06),
    11: (0.0, -6.678e-02, 1.027e-03, -8.977e-04, 1.992e-03, -3.315e-04, 7.618e-05, -1.528e-05),
    12: (0.0, -5.198e-02, -1.062e-02, 1.869e-02, -8.024e-03, 1.791e-03, -2.298e-04, 1.675e-05),
    13: (688.0, 1.083e-02, -1.573e-02, 5.941e-03, -1.989e-03, 4.913e-04, -7.961e-05, 4.941e-06),
    14: (-13.07, 3.989e-02, -1.461e-02, -3.546e-04, 1.204e-03, -2.641e-04, 2.126e-05, -4.995e-07),
    15: (0.0, 1.844e-02, -2.465e-02, 8.957e-03, -2.007e-03, 2.826e-04, -2.207e-05, 6.573e-07),
    16: (-0.5321, -7.769e-03, -1.115e-02, 4.287e-03, -8.279e-04, 9.104e-05, -5.334e-06, 1.247e-07),
    17: (-75.71, -4.921e-02, -3.762e-03, 3.704e-03, -6.114e-04, 4.592e-05, -1.647e-06, 2.225e-08),
    18: (-6.116, -3.718e-02, 6.307e-03, -7.139e-04, 5.231e-05, -2.41e-06, 6.472e-08, -8.165e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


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
