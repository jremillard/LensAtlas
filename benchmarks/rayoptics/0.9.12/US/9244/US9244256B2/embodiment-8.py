"""US9244256B2/embodiment-8: miniature camera lens, 5 elements, 3.6 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.6 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.073, None),  # 1: stop
    (3.02, 0.446, (1.544, 55.9)),
    (-12.971, 0.05, None),
    (2.338, 0.28, (1.607, 26.6)),
    (1.611, 0.234, None),  # 5
    (9.092, 0.649, (1.514, 56.8)),
    (-1.906, 0.361, None),
    (-0.495, 0.38, (1.607, 26.6)),
    (-0.856, 0.05, None),
    (1.789, 1.353, (1.53, 55.8)),  # 10
    (3.489, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.499, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.7752, -3.9971e-02, 3.1579e-02, -4.0484e-01, 9.4789e-01, -1.3896e+00, 1.0455e+00, -3.4628e-01),
    3: (89.874, -6.9702e-02, 4.4651e-02, -2.6298e-01, 2.9367e-01, -2.3966e-01, 1.5965e-01, -7.2472e-02),
    4: (-44.319, 1.8852e-01, -8.4392e-01, 2.0441e+00, -3.6208e+00, 3.9376e+00, -2.3389e+00, 5.5296e-01),
    5: (-4.7662, -1.0709e-01, 4.853e-02, -4.8564e-02, -2.0101e-01, 3.3678e-01, -2.6026e-01, 7.9718e-02),
    6: (57.007, -1.2956e-01, 1.0575e-01, -5.7918e-01, 1.1772e+00, -1.4203e+00, 9.0584e-01, -2.2033e-01),
    7: (-8.0599, -2.0817e-01, 1.1482e-01, -2.8066e-01, 3.1418e-01, -1.2652e-01, -5.0863e-02, 4.6179e-02),
    8: (-2.024, 9.7552e-02, -6.7077e-01, 1.2111e+00, -1.2206e+00, 7.4976e-01, -3.0622e-01, 7.1923e-02),
    9: (-1.4115, 4.1936e-01, -7.7023e-01, 8.2426e-01, -4.4949e-01, 7.9936e-02, 2.755e-02, -9.6533e-03),
    10: (-1.8667, -1.3203e-01, -3.8464e-03, 5.2906e-02, -4.497e-02, 1.7574e-02, -3.2232e-03, 2.2545e-04),
    11: (-90.0, 6.8448e-02, -7.5635e-02, 3.7149e-02, -1.1296e-02, 2.0501e-03, -2.0208e-04, 8.3112e-06),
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
