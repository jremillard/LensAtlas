"""US9488807B2/embodiment-3: miniature camera lens, 5 elements, 5.45 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.45 / 1.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.07, None),  # 1: stop
    (2.442, 1.51, (1.537, 55.9)),
    (4.443, 0.233, None),
    (2.045, 0.33, (1.62, 23.5)),
    (2.197, 0.879, None),  # 5
    (-10.72, 1.139, (1.527, 55.7)),
    (-37.201, 0.128, None),
    (3.717, 0.902, (1.527, 55.7)),
    (-2.969, 0.3, None),
    (-2.459, 0.5, (1.527, 55.7)),  # 10
    (3.741, 0.5, None),
    (0.0, 0.21, (1.51, 64.2)),
    (0.0, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.371, 2.0309e-02, -2.0469e-03, 1.7347e-03, -7.6959e-04, 2.2949e-04, -3.8029e-05, 2.9263e-06),
    3: (4.3398, -5.0649e-02, 2.1852e-02, -1.3361e-02, 7.3493e-03, -2.9447e-03, 6.6558e-04, -6.4272e-05),
    4: (-3.641, -1.2833e-02, -2.1483e-02, 1.5626e-02, -9.1498e-03, 4.3285e-03, -1.1435e-03, 1.2298e-04),
    5: (-7.7684, 6.7234e-02, -7.8791e-02, 5.3846e-02, -2.7053e-02, 1.0232e-02, -2.4092e-03, 2.6812e-04),
    6: (44.941, -1.1898e-02, -9.2735e-03, 9.9434e-03, -1.0754e-02, 6.2428e-03, -1.8999e-03, 2.4168e-04),
    7: (89.396, -5.8788e-02, -2.5701e-02, 2.8007e-02, -1.1687e-02, 2.5544e-03, -2.7857e-04, 1.1983e-05),
    8: (1.0537, -2.9301e-02, -1.4375e-02, 1.2714e-03, 1.7448e-03, -6.1782e-04, 3.4756e-05, 4.7466e-06),
    9: (-0.37924, 1.0721e-01, -4.093e-02, -6.6595e-03, 8.1713e-03, -2.2679e-03, 2.7264e-04, -1.2051e-05),
    10: (-9.1585, -1.2796e-02, -2.8249e-02, 1.3599e-02, -2.3151e-03, 1.4788e-04, 1.5781e-06, -4.0095e-07),
    11: (-0.24833, -5.2774e-02, 7.3578e-03, 6.7106e-04, -4.399e-04, 6.875e-05, -5.0045e-06, 1.4718e-07),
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
