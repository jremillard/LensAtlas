"""US8934180B2/embodiment-6: miniature camera lens, 5 elements, 2.26 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.26 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.028, None),  # 1: stop
    (1.368, 0.41, (1.542, 62.9)),
    (-6.314, 0.127, None),
    (-2.827, 0.308, (1.565, 55)),
    (-1.443, 0.118, None),  # 5
    (-0.788, 0.256, (1.639, 23.5)),
    (-1.523, 0.225, None),
    (-3.699, 0.264, (1.544, 55.9)),
    (-1.793, 0.03, None),
    (1.08, 0.559, (1.535, 55.7)),  # 10
    (0.657, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.7098, 1.3437e-01, -6.9821e-01, 1.0554e+00, -1.2818e+01, 1.6224e+00, -7.8089e+00, 0.0),
    3: (-1.0, -5.7203e-01, -1.8638e+00, 2.2807e+00, -9.906e+00, -1.4043e+01, 1.4678e+01, 0.0),
    4: (15.418, -7.1061e-01, -9.3307e-02, -1.5228e+01, 6.0044e+01, -1.6619e+02, 1.6411e+02, 0.0),
    5: (-14.018, -1.3492e+00, 6.2996e-01, -7.2984e-01, 2.6396e+00, 8.8958e-01, -3.3228e+00, 0.0),
    6: (-1.2184, -1.4665e+00, 3.1491e+00, -1.7416e+00, 1.3695e+01, -3.5017e+01, 2.6616e+01, 0.0),
    7: (-8.1479, -9.704e-01, 1.7705e+00, -3.7644e-01, -9.1882e-01, 1.2299e+00, 1.5313e-01, 0.0),
    8: (-13.903, 1.8e+00, -6.7271e+00, 1.607e+01, -2.7548e+01, 2.665e+01, -1.0938e+01, 0.0),
    9: (0.52707, 1.6889e+00, -2.4898e+00, 1.1331e+00, 7.8596e-01, -1.0965e+00, 4.4055e-01, -6.4589e-02),
    10: (-1.6875, -1.0165e+00, 1.7134e+00, -1.9326e+00, 1.3979e+00, -5.8205e-01, 1.2541e-01, -1.4842e-02),
    11: (-4.8549, -3.7038e-01, 4.884e-01, -4.9057e-01, 2.9742e-01, -1.0368e-01, 1.9102e-02, -1.487e-03),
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
