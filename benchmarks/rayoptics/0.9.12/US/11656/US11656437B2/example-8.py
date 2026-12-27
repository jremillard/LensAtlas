"""US11656437B2/example-8: miniature camera lens, 6 elements, 0.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.75 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.2316, 0.6, (1.74, 52.3)),  # 1
    (1.7007, 0.3029, None),
    (2.6015, 0.35, (1.54, 56.1)),
    (0.5263, 0.4771, None),
    (6.62, 0.6799, (1.62, 23.5)),  # 5
    (-10.6213, 0.1053, None),
    (0.0, 0.071, None),  # 7: stop
    (0.7816, 0.6309, (1.54, 56.1)),
    (-0.826, 0.03, None),
    (-3.0497, 0.26, (1.65, 19.2)),  # 10
    (1.0958, 0.1266, None),
    (0.93, 0.4072, (1.54, 56.1)),
    (8.2264, 0.057, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.6902, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.1689, 3.2367e-03, -7.9475e-02, 5.1288e-02, -1.0865e-02, 0.0, 0.0, 0.0),
    4: (-0.8837, 6.0676e-01, -1.6495e+00, 1.4924e+01, -6.1757e+01, 1.4455e+02, -1.4541e+02, 0.0),
    5: (99.0, -4.6627e-01, -1.9803e-01, 3.3472e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-89.7006, -1.1743e+00, 3.5573e+00, -7.3212e+00, 2.628e+01, -8.4889e+01, 1.2472e+02, 0.0),
    8: (-2.9818, -4.2915e-01, 2.9737e+00, -1.4947e+01, 3.3937e+01, -2.1808e+01, 0.0, 0.0),
    9: (0.2602, -1.114e+00, 8.2859e+00, -2.5108e+01, 3.3639e+01, -9.3135e-01, 0.0, 0.0),
    10: (19.1146, -2.3098e+00, 1.1015e+01, -4.5823e+01, 2.0708e+02, -7.8852e+02, 1.8199e+03, -1.7271e+03),
    11: (-7.0938, -1.0464e+00, 4.9497e+00, -1.8958e+01, 7.0059e+01, -1.7736e+02, 2.4061e+02, -1.3507e+02),
    12: (-14.3684, 9.8219e-01, -7.5473e+00, 3.3647e+01, -1.0377e+02, 2.0097e+02, -2.1889e+02, 1.0188e+02),
    13: (99.0, -6.3194e-02, -2.4286e-01, -2.7122e-01, 3.8695e-01, -1.8716e-01, 2.4297e-01, 0.0),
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
