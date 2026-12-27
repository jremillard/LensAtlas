"""US10578838B2/embodiment-10: miniature camera lens, 5 elements, 5.03 mm, f/2.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.03 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.466, None),  # 1: stop
    (1.403, 0.617, (1.545, 56.1)),
    (8.576, 0.157, None),
    (-9.673, 0.241, (1.681, 18.7)),
    (8.841, 0.179, None),  # 5
    (0.0, 0.168, None),
    (-7.272, 0.518, (1.681, 18.7)),
    (-7.665, 0.732, None),
    (41.31, 0.3, (1.58, 36)),
    (-10.666, 1.066, None),  # 10
    (-1.944, 0.3, (1.544, 56)),
    (-23.71, 0.3, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.67308, -5.045e-02, 3.4757e-01, -2.5578e+00, 1.039e+01, -2.5793e+01, 3.9517e+01, -3.655e+01, 1.8721e+01, -4.0893e+00),
    3: (4.5259, 1.8966e-03, 6.4837e-02, 1.4171e-01, -2.0035e+00, 8.7597e+00, -1.953e+01, 2.4154e+01, -1.5621e+01, 4.0545e+00),
    4: (87.41, 6.3785e-02, -2.3738e-02, 9.8227e-01, -4.9333e+00, 1.4545e+01, -2.6128e+01, 2.8133e+01, -1.6586e+01, 3.9871e+00),
    5: (-55.889, 2.306e-02, 5.4104e-01, -3.3666e+00, 1.57e+01, -4.5253e+01, 8.1585e+01, -8.867e+01, 5.3336e+01, -1.3839e+01),
    7: (0.0, -1.333e-01, -1.7177e-01, 1.1939e+00, -3.6239e+00, 5.8536e+00, -2.4967e+00, -5.9451e+00, 9.1862e+00, -4.0114e+00),
    8: (-99.0, -1.5625e-01, 1.0797e-01, -1.8542e-01, 2.9449e-01, -7.4939e-02, -4.0076e-01, 6.1679e-01, -3.6263e-01, 7.6957e-02),
    9: (17.298, -9.2485e-02, 1.5448e-02, -3.7471e-01, 8.0689e-01, -9.97e-01, 7.7918e-01, -3.6394e-01, 9.1548e-02, -9.4823e-03),
    10: (1.6315, 8.2599e-03, -1.2e-01, 8.8136e-02, -7.2622e-02, 6.8856e-02, -3.8509e-02, 1.1427e-02, -1.6973e-03, 9.888e-05),
    11: (-1.2905, 9.6972e-03, 3.5604e-02, -6.4835e-02, 4.9006e-02, -1.961e-02, 4.5169e-03, -6.0257e-04, 4.3324e-05, -1.2996e-06),
    12: (0.0, -4.8287e-02, 4.9841e-02, -4.7084e-02, 2.6281e-02, -9.0017e-03, 1.9342e-03, -2.5511e-04, 1.8828e-05, -5.9195e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
