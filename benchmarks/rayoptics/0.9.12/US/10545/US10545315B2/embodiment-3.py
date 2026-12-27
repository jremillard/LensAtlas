"""US10545315B2/embodiment-3: camera lens, 5 elements, 10.66 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.66 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.79, None),  # 1: stop
    (2.73, 1.472, (1.545, 56.1)),
    (116.07, 0.105, None),
    (-12.093, 0.35, (1.65, 21.5)),
    (5.065, 0.5, None),  # 5
    (0.0, 0.465, None),
    (3.596, 1.147, (1.661, 20.3)),
    (16.427, 0.325, None),
    (-8.24, 0.35, (1.65, 21.5)),
    (96.88, 1.424, None),  # 10
    (-5.528, 0.369, (1.544, 56)),
    (-19.635, 1.41, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.748, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11192, -2.4039e-03, -1.6877e-04, 1.7397e-06, -1.0874e-04, 3.556e-05, -4.8703e-06, 0.0),
    3: (99.0, 9.0957e-04, -2.4411e-03, 2.5999e-03, -1.4785e-03, 3.0961e-04, -2.1629e-05, 0.0),
    4: (32.676, 3.5776e-02, -1.5527e-02, 8.7099e-03, -3.3283e-03, 5.6853e-04, -2.9162e-05, 0.0),
    5: (-2.6508, 3.7183e-02, -8.5438e-03, 3.284e-03, 8.0673e-04, -9.4958e-04, 1.6947e-04, 0.0),
    7: (0.022456, -1.8518e-02, 2.2959e-03, -1.3568e-03, 2.0251e-03, -8.1672e-04, 9.1456e-05, 0.0),
    8: (15.454, -7.3697e-02, 3.7837e-03, 1.9443e-02, -1.1253e-02, 2.5222e-03, -2.0948e-04, 0.0),
    9: (-88.33, -7.4618e-03, 2.7355e-02, -2.7695e-02, 2.1637e-02, -1.3512e-02, 4.3687e-03, -5.2847e-04),
    10: (99.0, 9.3335e-02, 1.6385e-02, -2.1821e-02, 5.9019e-03, -3.2238e-03, 1.9042e-03, -3.504e-04),
    11: (-1.1384, 1.3864e-02, -2.1183e-03, -2.8341e-03, 2.6159e-03, -1.0303e-03, 2.0047e-04, -1.4683e-05),
    12: (-75.35, -2.9684e-03, -3.4395e-03, 3.3512e-04, 3.5944e-05, 1.9237e-05, -1.6377e-05, 2.5465e-06),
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
