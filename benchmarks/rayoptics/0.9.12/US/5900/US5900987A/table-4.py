"""US5900987A/table-4: projection lens, 10 elements, 41.138 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 41.138 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4998e-06, -3.5353e-09, 3.7569e-12, -1.0504e-15, -3.0877e-18, 2.432e-21),
    2: (0.0, -2.3321e-06, -4.6694e-09, -1.0033e-11, 1.7968e-14, -3.6978e-17, 1.7499e-20),
    9: (0.0, 9.4305e-07, -1.4481e-09, -1.3315e-12, 1.7778e-15, -1.2101e-18, -5.2403e-21),
    10: (0.0, 1.3499e-06, -1.7169e-09, -6.5111e-13, 5.5571e-16, 1.7201e-18, -8.3075e-21),
    18: (0.0, 1.2783e-07, 1.0188e-10, 6.5284e-14, -2.7744e-16, -3.2526e-19, -1.5926e-22),
    19: (0.0, 1.9315e-06, 3.8346e-10, 2.332e-13, -1.0526e-16, -6.0027e-19, -1.6353e-22),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.1192, 4.0, (1.491756, 57.44)),  # 1
    (28.6752, 21.75889, None),
    (256.8968, 3.0, (1.7725, 49.624284)),
    (47.0695, 8.52922, None),
    (48.37, 16.6, (1.60342, 38.03)),  # 5
    (-32.643, 3.0, (1.7725, 49.624284)),
    (0.0, 19.07, None),
    (0.0, 28.0, None),  # 8: stop
    (96.1698, 5.8, (1.590481, 30.87)),
    (117.8798, 1.4, None),  # 10
    (130.201, 6.5, (1.567324, 42.843119)),
    (-476.3686, 36.86854, None),
    (-128.7857, 4.0, (1.805184, 25.465194)),
    (179.5482, 8.0, (1.487489, 70.441164)),
    (-168.9204, 0.5, None),  # 15
    (69.83, 16.5, (1.487489, 70.441164)),
    (-62.5511, 0.5, None),
    (-87.8192, 7.0, (1.491756, 57.44)),
    (-103.0259, 33.25, None),
    (0.0, 102.5, (1.516798, 64.198258)),  # 20
    (0.0, 1.0, None),
    (0.0, 3.0, (1.508471, 61.266087)),
    (0.0, 9.973, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
