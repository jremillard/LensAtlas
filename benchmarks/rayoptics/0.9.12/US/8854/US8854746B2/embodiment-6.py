"""US8854746B2/embodiment-6: miniature camera lens, 5 elements, 3.81 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.81 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.265, None),  # 1: stop
    (1.609, 0.649, (1.544, 55.9)),
    (6.006, 0.069, None),
    (0.0, 0.256, None),
    (-2.681, 0.241, (1.634, 23.8)),  # 5
    (-100.0, 0.112, None),
    (2.859, 0.596, (1.544, 55.9)),
    (-4.611, 0.406, None),
    (-0.93, 0.474, (1.634, 23.8)),
    (-0.889, 0.05, None),  # 10
    (2.644, 0.59, (1.634, 23.8)),
    (1.178, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4008, 1.3505e-01, -5.0508e-02, 7.9729e-02, -1.9439e-01, 2.6066e-01, -1.4071e-01, 0.0),
    3: (-1.0, -2.2794e-02, -5.2846e-02, 5.0548e-02, -7.2576e-02, -1.1791e-01, 8.6809e-02, 0.0),
    5: (0.3955, -1.1233e-01, 1.2368e-01, -1.1073e-01, 1.6393e-01, -4.2934e-01, 2.8949e-01, 0.0),
    6: (-90.0, -2.8196e-01, 5.2154e-01, -6.1721e-01, 6.5195e-01, -4.9295e-01, 1.8654e-01, 0.0),
    7: (-31.417, -9.35e-02, -1.588e-03, 8.3109e-02, -1.2871e-01, 2.9824e-02, 0.0, 0.0),
    8: (4.0009, 1.1872e-02, -1.8912e-01, 1.8351e-01, -9.9426e-02, 2.1156e-02, 0.0, 0.0),
    9: (-1.8397, 1.1838e-01, -5.7638e-01, 6.703e-01, -2.9498e-01, 5.3565e-02, -4.8606e-03, -1.4769e-05),
    10: (-3.1506, -2.0098e-01, 1.5263e-01, -1.8971e-01, 1.9579e-01, -8.3819e-02, 1.2224e-02, -2.8401e-06),
    11: (-3.7738, -2.7829e-01, 1.7152e-01, -8.9855e-02, 2.4902e-02, -3.7111e-03, 3.3923e-04, 0.0),
    12: (-8.1126, -1.0907e-01, 5.0957e-02, -2.2083e-02, 5.9007e-03, -9.5221e-04, 8.2497e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
