"""US11156803B2/embodiment-6: miniature camera lens, 6 elements, 3.18 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 500.0
STOP = 1
EPD = 3.18 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.333, None),  # 1: stop
    (1.186, 0.561, (1.518, 63.5)),
    (4.78, 0.037, None),
    (7.343, 0.18, (1.66, 20.4)),
    (3.469, 0.179, None),  # 5
    (0.0, 0.107, None),
    (19.287, 0.281, (1.544, 56)),
    (-200.0, 0.214, None),
    (-19.833, 0.26, (1.582, 30.2)),
    (3.938, 0.161, None),  # 10
    (1.428, 0.516, (1.544, 56)),
    (113.336, 0.59, None),
    (-1.01, 0.27, (1.534, 55.9)),
    (-7.675, 0.15, None),
    (0.0, 0.145, (1.517, 64.2)),  # 15
    (0.0, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.48264, -3.5412e-02, -6.4142e-02, 2.9336e-01, -1.2053e+00, 1.8687e+00, -1.2671e+00, 0.0, 0.0, 0.0),
    3: (-3.6342, -2.2834e-01, 3.6452e-01, -2.7944e-01, 1.3477e-01, -4.8186e-01, 3.3118e-01, 0.0, 0.0, 0.0),
    4: (35.089, -2.489e-01, 6.6087e-01, -5.6384e-01, 1.4605e-01, 1.5104e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-21.075, 2.5364e-02, 4.7561e-01, -9.6805e-01, 2.931e+00, -5.362e+00, 4.9403e+00, 0.0, 0.0, 0.0),
    7: (-83.374, -1.8195e-01, -1.0353e-01, -8.5883e-01, 4.1966e+00, -9.2813e+00, 7.6222e+00, 0.0, 0.0, 0.0),
    8: (-90.0, -2.3515e-02, -1.5852e+00, 8.8592e+00, -3.2985e+01, 7.4152e+01, -9.8581e+01, 7.1121e+01, -2.1049e+01, 0.0),
    9: (-45.75, -2.7716e-01, 4.1658e-01, -5.4285e-01, -8.777e-02, 7.9766e-01, -6.2308e-01, 1.5557e-01, 0.0, 0.0),
    10: (-5.4511, -7.9969e-01, 1.5716e+00, -2.5065e+00, 2.8486e+00, -2.0197e+00, 8.4686e-01, -1.9362e-01, 1.8701e-02, 0.0),
    11: (-7.4176, -2.7044e-01, 3.1379e-01, -4.2169e-01, 4.4338e-01, -3.5994e-01, 1.984e-01, -6.5546e-02, 1.1565e-02, -8.372e-04),
    12: (0.0, 3.1123e-02, -2.5338e-01, 4.4735e-01, -4.0966e-01, 2.2137e-01, -7.3818e-02, 1.4918e-02, -1.6747e-03, 8.0323e-05),
    13: (-3.1233, -2.5424e-01, 1.8586e-01, 7.794e-02, -1.4298e-01, 7.3207e-02, -1.9566e-02, 2.9631e-03, -2.4165e-04, 8.2766e-06),
    14: (-90.0, -1.208e-01, 1.1559e-01, -5.6969e-02, 1.2524e-02, -1.7807e-04, -6.3238e-04, 1.7114e-04, -1.9878e-05, 8.8344e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
