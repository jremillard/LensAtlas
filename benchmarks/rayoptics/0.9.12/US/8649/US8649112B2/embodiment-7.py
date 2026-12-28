"""US8649112B2/embodiment-7: miniature camera lens, 5 elements, 4.77 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.77 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (1.35104, 0.741, (1.544, 55.9)),
    (7.2907, 0.084, None),
    (-2.60342, 0.418, (1.65, 21.4)),
    (-3.7581, 0.312, None),  # 5
    (5.7048, 0.255, (1.64, 23.3)),
    (4.2754, 0.564, None),
    (-0.63088, 0.25, (1.544, 55.9)),
    (-0.96, 0.05, None),
    (4.2818, 1.0, (1.53, 55.8)),  # 10
    (-12.8642, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.923, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0124571, -1.74239e-02, -2.61747e-02, 8.88595e-04, -1.68459e-02, -6.90132e-02, 0.0, 0.0),
    3: (0.0, -8.58005e-02, -2.71883e-02, -3.29177e-02, -1.98644e-02, 7.20661e-03, 0.0, 0.0),
    4: (-1.0, 1.11158e-01, 7.25415e-02, 2.16986e-02, -6.08346e-02, 3.99127e-02, 0.0, 0.0),
    5: (-23.042, 9.87563e-02, 2.14071e-01, -2.35253e-01, 2.51174e-01, 7.39588e-02, 0.0, 0.0),
    6: (-23.5842, -1.8502e-01, -1.36485e-01, -2.36569e-02, -6.99553e-02, -6.13482e-02, 1.97016e-02, -3.63782e-02),
    7: (-68.5996, -8.26415e-02, -8.2335e-02, -6.58623e-03, 1.30651e-02, 3.08508e-02, 0.0, 0.0),
    8: (-1.305, 2.8492e-01, -8.48789e-02, -2.09619e-02, 1.45297e-02, 3.59334e-03, 0.0, 0.0),
    9: (-1.10333, 1.55988e-01, -4.20303e-03, -9.13746e-03, -5.71201e-03, 1.53745e-03, 0.0, 0.0),
    10: (-100.0, -7.6187e-02, 1.08369e-02, -1.30472e-03, 2.8917e-04, 3.77172e-06, 0.0, 0.0),
    11: (0.0, -2.87242e-02, -2.09426e-03, -4.64244e-04, 2.44926e-04, -2.58287e-05, -1.80237e-06, 0.0),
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
