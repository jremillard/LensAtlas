"""US9874722B2/embodiment-5: miniature camera lens, 5 elements, 3.072 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.072 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17441, None),  # 1: stop
    (1.877, 0.291633, (1.583, 30.2)),
    (4.06658, 0.316187, None),
    (-10.1091, 0.409057, (1.565, 58)),
    (-12.4837, 0.051233, None),  # 5
    (5.92541, 0.576756, (1.65, 21.4)),
    (32.70513, 0.182028, None),
    (-2.6559, 1.436919, (1.565, 58)),
    (-0.88685, 0.05, None),
    (5.3738, 0.719329, (1.634, 23.8)),  # 10
    (0.94863, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.362488, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.898419, 7.57889e-02, 2.00574e-02, -5.35177e-02, 1.12972e-01, -1.0736e-01, 2.2206e-02),
    3: (2.201514, 1.96262e-02, -5.1128e-02, 1.22456e-01, -1.77441e-01, 6.61941e-02, -1.12144e-02),
    4: (47.365798, -2.77771e-02, -3.83429e-02, 6.9824e-03, -1.07919e-02, -9.59444e-02, 2.19634e-02),
    5: (49.999846, -3.17649e-01, 1.12207e-01, 1.11784e-02, -1.043e-01, 1.29766e-02, -1.95273e-02),
    6: (-50.0, -3.05247e-01, 1.29093e-02, 7.52215e-02, -4.1052e-01, 4.97363e-01, -3.04967e-01),
    7: (48.577511, -3.1156e-02, -4.89053e-02, 3.06016e-02, -1.08111e-02, 4.23316e-04, 7.68035e-04),
    8: (-4.171536, -1.71318e-02, 2.16362e-02, -1.23317e-02, 4.09103e-03, 8.35031e-04, -3.9241e-04),
    9: (-2.809738, -5.28008e-02, -2.52606e-02, 2.08644e-02, -6.71711e-03, 9.11449e-04, 3.81218e-05),
    10: (-50.0, -1.77724e-02, -2.3654e-02, -7.86477e-03, 1.16802e-02, -3.81466e-03, 3.89495e-04),
    11: (-5.295357, -1.06711e-02, -1.22919e-02, 5.10738e-03, -9.07942e-04, 7.46277e-05, -2.32533e-06),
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
