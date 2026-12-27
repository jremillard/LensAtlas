"""US9235031B2/embodiment-6: wide-angle lens, 5 elements, 2.16 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.16 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.8543, 0.3, (1.544, 56.5)),  # 1
    (3.4137, 0.41, None),
    (0.0, 0.05, None),  # 3: stop
    (4.3915, 0.7, (1.515, 57)),
    (-2.7294, 0.07, None),  # 5
    (-5.6168, 0.23, (1.632, 23)),
    (-95.0, 0.18, None),
    (-3.9399, 1.02, (1.544, 56.5)),
    (-0.7545, 0.03, None),
    (1.6393, 0.47, (1.632, 23)),  # 10
    (0.6862, 0.48, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (30.0, 2.065e-01, -6.0262e-02, 5.0554e-02, -2.0906e-02, 4.8691e-02, -5.6987e-03),
    2: (7.1623, 3.6892e-01, -8.511e-02, 1.2958e-02, 7.5034e-01, -5.4383e-02, 6.3247e-05),
    4: (-26.124, 3.4847e-02, -3.1956e-01, 9.3965e-01, -2.5905e+00, 3.7777e-02, -8.4197e-03),
    5: (10.523, -5.0346e-01, 1.2467e-01, 2.4663e-02, 2.8547e-03, -8.3793e-02, -4.0316e-03),
    6: (30.0, -5.5771e-01, 6.0971e-02, -9.5976e-02, 3.8723e-01, 8.8045e-02, -4.1894e-03),
    7: (30.0, -7.4274e-02, -1.8597e-02, 6.0064e-02, -7.103e-02, 7.558e-03, 1.4973e-02),
    8: (13.541, 6.3077e-02, 6.6368e-02, -1.1087e-01, -1.2623e-01, 2.673e-01, -1.4195e-01),
    9: (-2.7442, -1.7194e-01, 5.8288e-02, -2.8382e-02, 5.0202e-03, 3.0399e-03, -4.8684e-03),
    10: (-1.1289, -1.9918e-01, 4.3709e-02, -1.1233e-02, 1.0411e-03, 2.6616e-05, -4.3396e-06),
    11: (-3.3277, -9.2273e-02, 2.6556e-02, -6.2148e-03, 8.4943e-04, -6.25e-05, 1.3911e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
