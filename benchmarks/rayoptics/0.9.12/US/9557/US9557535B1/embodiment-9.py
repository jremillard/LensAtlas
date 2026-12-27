"""US9557535B1/embodiment-9: miniature camera lens, 5 elements, 2.53 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.53 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.083, None),  # 1: stop
    (1.442, 0.208, (1.544, 55.9)),
    (3.426, 0.038, None),
    (4.075, 0.304, (1.53, 55.8)),
    (31.927, 0.249, None),  # 5
    (65.81, 0.2, (1.633, 23.4)),
    (2.96, 0.145, None),
    (-12.447, 0.89, (1.544, 55.9)),
    (-0.797, 0.13, None),
    (1.744, 0.35, (1.53, 55.8)),  # 10
    (0.572, 0.6, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21972, -7.6792e-02, 8.3407e-01, -9.3609e+00, 4.9812e+01, -1.5289e+02, 2.3741e+02, -1.47e+02),
    3: (1.892, 1.1168e-01, -4.8708e-01, 7.7743e+00, -5.1373e+01, 1.6027e+02, -2.4968e+02, 1.4664e+02),
    4: (-90.0, 2.2638e-01, 7.4909e-01, -8.2133e+00, 5.2191e+01, -1.8458e+02, 3.3182e+02, -2.3682e+02),
    5: (90.0, -1.6769e-01, -1.1721e+00, 1.2419e+01, -6.897e+01, 2.0525e+02, -3.1363e+02, 1.9313e+02),
    6: (90.0, -8.1843e-01, 1.3703e+00, -1.2269e+01, 6.8366e+01, -2.0383e+02, 3.1426e+02, -1.9577e+02),
    7: (-88.871, -2.3253e-01, 3.1816e-01, -2.7918e+00, 1.3183e+01, -2.7369e+01, 2.7413e+01, -1.0718e+01),
    8: (-90.0, 1.5963e-02, 2.0249e-01, -8.1794e-01, 1.947e+00, -2.5618e+00, 1.7227e+00, -4.7921e-01),
    9: (-4.0203, -3.653e-01, 6.4499e-01, -8.9336e-01, 8.3566e-01, -3.5492e-01, 4.1716e-02, 4.6314e-03),
    10: (-34.02, -3.2683e-01, 1.5594e-01, -8.3492e-02, 6.0841e-02, -2.2181e-02, 3.3277e-03, -1.4578e-04),
    11: (-4.1078, -1.9528e-01, 1.188e-01, -5.5476e-02, 1.5524e-02, -2.3204e-03, 1.1856e-04, 5.3449e-06),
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
