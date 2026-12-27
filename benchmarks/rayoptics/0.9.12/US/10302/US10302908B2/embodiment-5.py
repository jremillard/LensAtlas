"""US10302908B2/embodiment-5: miniature camera lens, 6 elements, 2.555 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.555 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.08445, 0.878363, (1.59349, 67)),  # 1
    (5.38456, 1.762624, None),
    (14.13393, 0.735907, (1.565, 58)),
    (2.3699, 1.50861, None),
    (5.18797, 4.008553, (1.65, 21.4)),  # 5
    (9.66187, 0.430316, None),
    (0.0, 0.578034, None),  # 7: stop
    (-18.8149, 1.319616, (1.565, 58)),
    (-3.38679, 0.094508, None),
    (5.95244, 3.353675, (1.565, 58)),  # 10
    (-3.57578, 0.081438, None),
    (-3.29245, 1.183025, (1.65, 21.4)),
    (-7.86314, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 2.715328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.664034, 7.15778e-04, -2.89941e-06, -1.43016e-07, -3.19507e-08),
    4: (-0.592161, -3.36189e-03, 7.55903e-05, 2.90932e-05, -1.21715e-06),
    5: (-3.616903, 1.31594e-04, 3.55809e-05, 1.51621e-06, 9.25671e-09),
    6: (19.93441, 5.413e-03, 3.46193e-04, 3.778e-04, 1.55075e-05),
    8: (39.762995, 2.47499e-03, -1.67374e-04, -1.34995e-04, 2.35573e-05),
    9: (0.625535, -8.178e-04, -2.83858e-04, -1.63484e-05, -9.95587e-06),
    10: (-1.320795, -9.75766e-04, -5.24725e-05, 1.04915e-06, -2.40475e-06),
    11: (-0.018458, -1.27375e-03, 1.73659e-04, 7.04051e-06, 1.15367e-06),
    12: (-0.137758, 3.64019e-04, -9.76519e-06, 2.23648e-05, 2.32023e-06),
    13: (-13.760266, 1.67432e-03, 8.41341e-07, -9.75738e-06, 2.30307e-07),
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
