"""US9411133B1/embodiment-2: miniature camera lens, 5 elements, 5.31 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.31 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.504, 0.663, (1.544, 55.9)),
    (11.436, 0.04, None),
    (4.998, 0.4, (1.64, 23.3)),
    (1.794, 0.325, None),  # 5
    (3.982, 0.285, (1.544, 55.9)),
    (7.661, 0.928, None),
    (-2.642, 0.306, (1.64, 23.3)),
    (-2.839, 0.194, None),
    (2.212, 0.281, (1.64, 23.3)),  # 10
    (1.637, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.879, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.087952, -3.5796e-03, 3.3779e-02, -4.6115e-02, -3.6305e-02, 8.6358e-02, -4.0893e-02, 0.0),
    3: (-90.0, -5.8184e-02, 1.4351e-01, -8.6916e-02, -2.1469e-02, 4.1507e-02, -1.9618e-02, 0.0),
    4: (-61.786, -1.1111e-01, 2.0541e-01, 3.3553e-02, -2.5285e-01, 1.9676e-01, -5.2619e-02, 0.0),
    5: (-8.3476, -7.8177e-02, 2.1726e-01, -2.4354e-01, 5.8371e-01, -6.4121e-01, 2.4943e-01, 0.0),
    6: (-51.785, -2.8541e-01, 5.8023e-01, -1.782e+00, 4.901e+00, -6.5897e+00, 4.2504e+00, -1.083e+00),
    7: (-13.288, -1.6287e-01, 2.2402e-01, -1.2876e-01, 6.1274e-01, -6.249e-01, 1.8064e-01, -1.6723e-03),
    8: (-50.821, -1.525e-01, 1.4511e-01, -6.916e-02, 3.6751e-02, -2.5089e-02, 1.0057e-02, 0.0),
    9: (0.45189, 2.8305e-02, -1.5401e-01, 2.8518e-01, -2.0157e-01, 6.9513e-02, -1.1654e-02, 7.1842e-04),
    10: (-46.915, -3.4961e-01, 9.6316e-02, 4.051e-02, -2.4634e-02, 4.6643e-03, -3.505e-04, 1.1138e-05),
    11: (-18.811, -2.8562e-01, 1.5556e-01, -6.4374e-02, 1.9424e-02, -4.4068e-03, 8.4527e-04, -7.7575e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
