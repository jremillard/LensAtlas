"""US10444471B2/embodiment-4: wide-angle lens, 7 elements, 2.85 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.85 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-34.871, 0.156, (1.669, 19.5)),  # 1
    (-6.558, 0.01, None),
    (5.328, 0.222, (1.582, 30.2)),
    (2.5, 0.084, None),
    (0.0, 0.073, None),  # 5: stop
    (2.435, 0.71, (1.544, 56)),
    (-2.129, 0.061, None),
    (-202.84, 0.265, (1.614, 26)),
    (2.367, 0.443, None),
    (-10.852, 0.271, (1.669, 19.5)),  # 10
    (17.484, 0.082, None),
    (-5.477, 0.82, (1.544, 56)),
    (-0.718, 0.01, None),
    (2.374, 0.521, (1.582, 30.2)),
    (0.658, 0.9, None),  # 15
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.168, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 3.9292e-03, -1.0175e-02, -1.454e-02, 4.541e-03, 0.0, 0.0),
    2: (-90.0, 4.852e-02, 5.6861e-02, -1.7879e-01, 9.3495e-02, 0.0, 0.0),
    3: (-39.806, -1.4567e-01, 3.7878e-01, -5.9018e-01, 3.0204e-01, 0.0, 0.0),
    4: (-10.643, -3.3453e-01, 3.9033e-01, -4.5607e-01, 2.4837e-01, 0.0, 0.0),
    6: (-9.4487, -5.196e-02, -7.3333e-02, 2.2118e-02, -6.8945e-03, 0.0, 0.0),
    7: (-6.3529, -2.6692e-02, -2.2919e-01, 2.2493e-01, -9.5372e-02, 0.0, 0.0),
    8: (90.0, -1.201e-01, -2.0549e-01, 3.5342e-01, -2.1489e-01, 4.4415e-02, 0.0),
    9: (0.53244, -1.7546e-01, 5.1545e-02, 9.6736e-03, -3.5847e-02, 8.4658e-03, 0.0),
    10: (38.252, -9.9707e-02, 1.1923e-01, -2.8298e-01, 1.8309e-01, -3.5912e-02, 0.0),
    11: (-88.565, -2.6103e-01, 3.2334e-01, -3.2475e-01, 1.7025e-01, -4.1801e-02, 4.0807e-03),
    12: (6.7662, -2.4494e-01, 2.6783e-01, -7.2814e-02, -1.3804e-02, 1.256e-02, -2.2052e-03),
    13: (-4.1134, -3.0251e-01, 3.7173e-01, -3.6724e-01, 2.327e-01, -6.8859e-02, 7.4307e-03),
    14: (-0.86798, -8.9492e-02, 2.3744e-02, -7.9564e-03, 1.9556e-03, -2.3098e-04, 9.7659e-06),
    15: (-4.3363, -2.3257e-02, 5.476e-04, 1.0468e-03, -3.401e-04, 4.4025e-05, -2.1078e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
