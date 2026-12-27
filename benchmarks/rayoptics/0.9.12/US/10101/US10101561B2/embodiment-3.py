"""US10101561B2/embodiment-3: miniature camera lens, 5 elements, 3.35 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.35 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.16, None),  # 1
    (0.0, -0.16, None),  # 2: stop
    (1.172, 0.479, (1.544, 56)),
    (8.872, 0.03, None),
    (38.922, 0.195, (1.65, 21.4)),  # 5
    (3.202, 0.295, None),
    (-29.017, 0.29, (1.65, 21.4)),
    (71.504, 0.491, None),
    (-9.666, 0.586, (1.544, 56)),
    (-0.95, 0.205, None),  # 10
    (-4.597, 0.33, (1.544, 56)),
    (1.09, 0.38, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.3032, 5.4995e-01, -9.553e-01, 1.7778e+00, -2.6835e+00, 2.5611e+00, -1.7283e+00),
    4: (108.3, -2.3465e-01, -2.2344e-01, 6.7115e+00, -2.5331e+01, 3.6318e+01, -1.8996e+01),
    5: (-78.511, -1.0387e-01, 3.5714e-01, 4.9115e+00, -2.0513e+01, 3.0079e+01, -1.5186e+01),
    6: (13.248, 1.4748e-02, 7.6289e-01, -1.9302e+00, 5.5979e+00, -1.0043e+01, 8.1314e+00),
    7: (139.55, -3.1986e-01, 5.9614e-02, 4.2589e-01, -2.8265e+00, 6.6074e+00, -5.2382e+00),
    8: (-141.53, -2.3878e-01, 9.649e-02, -4.85e-02, -2.1877e-01, 6.8488e-01, -4.0041e-01),
    9: (-50.325, -2.832e-02, 2.0047e-01, -4.1564e-01, 2.7288e-01, -7.206e-02, 6.687e-03),
    10: (-6.106, -1.2992e-01, 4.9726e-01, -6.4484e-01, 3.939e-01, -1.1833e-01, 1.4047e-02),
    11: (-200.0, -7.246e-02, -1.452e-02, 3.8511e-02, -1.569e-02, 2.59e-03, -1.6e-04),
    12: (-5.7726, -1.4138e-01, 7.6866e-02, -2.869e-02, 6.472e-03, -7.9e-04, 3.91e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
