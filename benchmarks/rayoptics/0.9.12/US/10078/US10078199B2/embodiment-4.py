"""US10078199B2/embodiment-4: miniature camera lens, 7 elements, 3.886 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.886 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.68770294, 1.593, (1.565, 58)),  # 1
    (5.966711241, 2.761, None),
    (10.67659157, 0.416, (1.565, 57.99)),  # 3: stop
    (6.981489945, 1.066, None),
    (14.14388485, 24.241, (1.661, 20.4)),  # 5
    (10.33320715, 1.163, None),
    (0.0, -1.113, None),
    (9.59719995, 5.435, (1.565, 58)),
    (-5.601379117, 0.05, None),
    (11.68231418, 2.635, (1.514, 56.8)),  # 10
    (5.168138235, 3.562, None),
    (4.563074171, 4.976, (1.565, 58)),
    (4.38790537, 0.885, None),
    (3.52584168, 1.03, (1.565, 58)),
    (6.349618178, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.005, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (26.92929, -6.527203e-05, -8.847359e-07, 2.183372e-08, -1.712347e-10),
    2: (-0.4904786, -5.107877e-04, 8.669545e-07, 1.448861e-07, -1.088645e-09),
    3: (-2.100232, -6.453453e-05, -2.896494e-07, 1.034881e-07, -3.023756e-09),
    4: (-0.2791895, -2.790492e-05, -5.9303e-06, -3.355335e-07, 1.810344e-09),
    5: (-2.495793, 1.501929e-04, 1.329745e-06, -1.810532e-07, 2.153237e-09),
    6: (2.188255, -2.282977e-04, -1.473437e-05, -3.914846e-08, 9.672767e-10),
    8: (0.4143166, -3.501106e-05, -6.175463e-06, -2.672832e-07, 6.044887e-09),
    9: (-5.938319, -2.155511e-04, 3.480828e-06, -1.300815e-08, -6.344419e-09),
    10: (1.62653, 8.868171e-05, -1.794863e-05, 2.475547e-09, -8.117028e-09),
    11: (-7.869428, -9.564321e-04, 1.265197e-05, -8.816919e-07, 1.354039e-08),
    12: (-0.2555714, -6.509558e-04, 1.222273e-05, -7.194922e-07, -1.875519e-08),
    13: (-1.192873, 2.090873e-03, 7.379816e-04, -3.84449e-05, 4.074203e-06),
    14: (-5.653435, 6.988227e-03, -1.741434e-03, 1.744752e-04, -1.785205e-05),
    15: (-10.6181, -7.926224e-04, -9.414969e-04, -2.728742e-05, 2.904129e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
