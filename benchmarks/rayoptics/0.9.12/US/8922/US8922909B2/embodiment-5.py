"""US8922909B2/embodiment-5: miniature camera lens, 5 elements, 3.58 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.58 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.92, 0.4, (1.544, 55.9)),
    (8.304, 0.012, None),
    (1.761, 0.23, (1.64, 23.3)),
    (1.261, 0.279, None),  # 5
    (21.828, 0.423, (1.544, 55.9)),
    (-2.372, 0.664, None),
    (-0.467, 0.318, (1.64, 23.3)),
    (-0.868, 0.059, None),
    (1.25, 1.161, (1.544, 55.9)),  # 10
    (6.162, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.38, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2073, 2.4422e-03, -3.3738e-02, -2.3463e-02, -1.2298e-01, 2.6706e-01, -2.871e-01, 3.1835e-05),
    3: (99.0, 4.2679e-02, -1.0949e-01, -1.911e-01, -2.0823e-01, 3.5859e-01, -2.1104e-01, 3.3569e-05),
    4: (-9.2527, 5.8938e-02, -3.9721e-02, -1.9504e-01, -9.3475e-02, -1.4695e-01, 2.8033e-01, 1.7263e-01),
    5: (-5.4246, 6.9015e-02, -9.8064e-02, 3.5137e-01, -1.2152e+00, 1.4063e+00, -6.6888e-01, 1.1473e-01),
    6: (99.0, -9.3742e-02, -6.7721e-02, 4.7605e-02, 1.1916e-01, -7.4447e-03, -1.2667e-02, 2.5948e-02),
    7: (1.3017, -7.104e-02, 5.8007e-02, -2.6669e-01, 3.73e-01, 0.0, 0.0, 0.0),
    8: (-2.1426, -2.4886e-01, 2.1485e-01, 2.6326e-03, 8.861e-03, 4.9003e-03, 4.4013e-03, -2.1303e-02),
    9: (-0.84275, 1.2873e-01, 3.5434e-03, 2.67e-02, -3.3857e-03, -2.9769e-03, -1.0091e-03, 3.6516e-04),
    10: (-10.817, -4.0235e-02, 7.3124e-03, 1.676e-03, -3.7414e-03, 1.4978e-03, -2.3483e-04, 1.3195e-05),
    11: (-3.2239, -4.7833e-02, 2.3226e-03, 4.7641e-03, -3.245e-03, 9.0544e-04, -1.2376e-04, 6.8178e-06),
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
