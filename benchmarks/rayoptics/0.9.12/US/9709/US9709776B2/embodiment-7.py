"""US9709776B2/embodiment-7: miniature camera lens, 6 elements, 5.32 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.32 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.592, 0.865, (1.535, 55.8)),  # 1
    (15.551, 0.09, None),
    (0.0, 0.0, None),  # 3: stop
    (9.569, 0.145, (1.633, 23.4)),
    (2.362, 0.369, None),  # 5
    (312.064, 0.342, (1.53, 55.8)),
    (-20.665, 0.297, None),
    (-1946.05, 0.518, (1.53, 55.8)),
    (-7.303, 1.394, None),
    (9.247, 0.482, (1.514, 56.8)),  # 10
    (1.766, 0.109, None),
    (13.578, 0.593, (1.639, 23.3)),
    (-66.641, 0.23, None),
    (0.0, 0.165, (1.517, 64.2)),
    (0.0, 0.091, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.025132, 1.0186e-02, -7.0641e-03, 2.9171e-02, -2.5492e-02, 1.4564e-02, 0.0, 0.0),
    2: (85.297, -1.2236e-02, 8.8111e-03, 4.065e-01, -8.3341e-01, 7.6893e-01, -3.0796e-01, 0.0),
    4: (81.337, -1.3874e-01, 3.2515e-01, 2.5039e-01, -1.3843e+00, 1.4322e+00, -5.4095e-01, 0.0),
    5: (-3.0776, -6.7255e-02, 4.3497e-01, -1.5554e-01, -3.3494e-01, 1.7974e-01, 0.0, 0.0),
    6: (-90.0, -3.1413e-02, 1.1386e-01, 2.6692e-01, -5.6639e-01, 4.562e-01, -1.6375e-01, 0.0),
    7: (-71.654, 2.8313e-03, 8.2738e-02, 1.3806e-01, -3.0693e-01, 2.5174e-01, -7.697e-02, 0.0),
    8: (90.0, 1.3249e-03, 2.343e-02, -4.8133e-03, -4.3114e-05, 0.0, 0.0, 0.0),
    9: (30.656, -1.1078e-02, 5.6798e-03, 3.5729e-03, 1.4912e-04, 0.0, 0.0, 0.0),
    10: (-39.272, -1.8675e-01, -6.5742e-02, 1.5379e-01, -8.5753e-02, 1.1999e-02, 6.6836e-03, -2.1514e-03),
    11: (-0.15174, -2.5697e-01, 6.0816e-02, 6.4143e-02, -6.7558e-02, 2.7002e-02, -5.0795e-03, 3.6109e-04),
    12: (54.004, -6.2043e-02, 1.3525e-01, -9.6244e-02, 3.5069e-02, -7.1187e-03, 8.1125e-04, -5.0376e-05),
    13: (90.0, -3.0781e-02, 9.0619e-02, -6.0158e-02, 1.953e-02, -3.486e-03, 3.603e-04, -2.4081e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
