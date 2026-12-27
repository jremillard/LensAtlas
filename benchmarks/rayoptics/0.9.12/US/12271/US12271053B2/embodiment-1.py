"""US12271053B2/embodiment-1: camera lens, 4 elements, 4.86 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.86 / 1.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.6058, 0.7, (1.508, 64.2)),  # 1
    (2.3808, 0.902, None),
    (2.6079, 2.324, (1.787, 46.6)),
    (89.2857, 0.103, None),
    (0.0, 0.735, None),  # 5: stop
    (-4.18, 1.9, (1.641, 19.5)),
    (-1.9761, 0.05, None),
    (2.6145, 0.43, (1.594, 25.6)),
    (1.5272, 1.0, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 1.835, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (2.70927, -3.03515912e-04, -7.70774452e-02, 1.66351892e-01, -2.19156498e-01, 1.57740996e-01, -5.89056183e-02, 8.70102697e-03),
    7: (-4.84371, -2.49188249e-02, 1.13036945e-02, -7.9078135e-03, 2.79027516e-03, -4.29043639e-04, 1.65835761e-07, 4.79718011e-06),
    8: (-16.6867, -2.1376164e-02, 2.14441419e-02, -1.37983899e-02, 5.26535084e-03, -1.15845137e-03, 1.35115999e-04, -6.39813441e-06),
    9: (-6.46819, -3.26434593e-02, 2.51554262e-02, -1.31314362e-02, 4.32691142e-03, -8.50580115e-04, 9.02012967e-05, -3.91671513e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
