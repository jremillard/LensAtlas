"""US9989741B1/embodiment-6: miniature camera lens, 5 elements, 9.13 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 9.13 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.225, None),  # 1: stop
    (5.03, 1.778, (1.545, 56.1)),
    (-5.42, 0.05, None),
    (-4.843, 1.504, (1.614, 26)),
    (100.0, 0.092, None),  # 5
    (12.67, 0.887, (1.566, 37.4)),
    (10.076, 0.317, None),
    (2.459, 1.226, (1.566, 37.4)),
    (2.943, 0.438, None),
    (0.0, 0.402, None),  # 10
    (-98.901, 0.778, (1.566, 37.4)),
    (6.928, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.531, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.507, -2.749e-03, -3.5331e-04, -3.8149e-04, 1.401e-04, -3.5549e-05, 4.7102e-06, -3.1748e-07),
    3: (-0.55486, 1.7886e-02, -1.5287e-02, 2.623e-03, 1.3022e-03, -7.403e-04, 1.4896e-04, -1.3026e-05),
    4: (1.8197, 3.377e-02, -1.7208e-02, 4.3526e-03, 3.916e-04, -4.9713e-04, 1.2645e-04, -1.4369e-05),
    5: (-90.0, 2.8606e-02, -2.4032e-02, 1.839e-02, -7.7716e-03, 1.7081e-03, -1.2279e-04, -7.774e-06),
    6: (43.423, 1.3474e-02, -2.2562e-02, 1.8221e-02, -7.4607e-03, 1.4868e-03, -7.4041e-05, -1.0299e-05),
    7: (-90.0, -3.829e-02, 8.0127e-03, -1.9774e-03, 2.7158e-04, 3.9169e-05, -3.0343e-05, 5.9995e-06),
    8: (-4.2652, -1.1875e-02, 3.4267e-03, -3.7878e-03, 1.4471e-03, -4.1145e-04, 6.4209e-05, -3.8667e-06),
    9: (-2.0375, -5.4924e-04, 2.9939e-03, -2.2424e-03, 3.5169e-04, 5.9942e-05, -9.6278e-06, -9.8702e-08),
    11: (90.0, -6.8786e-02, 9.9799e-03, -4.8282e-04, -4.7224e-04, 1.3654e-04, 7.446e-06, -1.2277e-06),
    12: (4.4346, -5.7339e-02, 1.2332e-02, -2.1387e-03, 1.7245e-05, 9.3501e-05, -1.9427e-05, 1.2566e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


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
