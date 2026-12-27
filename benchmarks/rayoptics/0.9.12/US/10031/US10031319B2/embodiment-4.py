"""US10031319B2/embodiment-4: miniature camera lens, 6 elements, 3.894 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.894 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.43957089, 7.551, (1.661, 20.4)),  # 1
    (7.272587395, 2.689, None),
    (15.77329662, 1.204, (1.565, 58)),
    (3.652720789, 4.945, None),
    (250.2993495, 15.319, (1.661, 20.4)),  # 5
    (30.10406714, 0.443, None),
    (0.0, -0.392, None),  # 7: stop
    (11.10344619, 4.121, (1.565, 58)),
    (-12.30274886, 1.489, None),
    (6.804270353, 4.696, (1.565, 58)),  # 10
    (-19.11884977, 0.533, None),
    (-19.53609373, 5.418, (1.661, 20.4)),
    (-18.18195851, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.68, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3742203, -1.134993e-05, 2.143383e-07, -2.208273e-09, 2.834721e-11),
    2: (-0.3317222, -2.972451e-04, 2.667301e-06, 5.987771e-08, 9.966839e-10),
    3: (1.098683, 2.881603e-05, 7.230043e-08, -3.68197e-08, 1.018979e-10),
    4: (-1.247371, 2.408402e-03, 1.54862e-05, -6.379421e-07, 1.207509e-09),
    5: (24.79424, -1.081163e-04, 1.702964e-06, 1.054936e-07, -4.275267e-09),
    6: (16.68624, -1.771239e-04, 2.140118e-05, -3.068005e-07, -7.184557e-09),
    8: (-12.10325, 8.60732e-04, -7.321599e-06, 2.655294e-07, -1.85116e-10),
    9: (-6.073039, -3.880301e-04, 1.104175e-05, -2.678925e-07, 1.854784e-08),
    10: (-0.2364919, -6.788786e-05, 1.138287e-06, 2.125748e-08, 6.449161e-09),
    11: (6.688469, 2.161091e-04, -2.819064e-05, 1.839307e-06, -2.39024e-08),
    12: (12.78124, -5.862967e-04, 5.421206e-06, 3.945899e-07, 1.223898e-08),
    13: (17.69843, 2.908874e-03, -2.877374e-05, 7.152595e-06, -1.897115e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
