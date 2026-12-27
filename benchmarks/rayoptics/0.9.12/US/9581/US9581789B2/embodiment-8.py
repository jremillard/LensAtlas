"""US9581789B2/embodiment-8: miniature camera lens, 5 elements, 5.39 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.39 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.429, 0.684, (1.544, 55.9)),  # 1
    (-77.885, 0.01, None),
    (0.0, 0.04, None),  # 3: stop
    (-39.429, 0.3, (1.639, 23.5)),
    (2.913, 0.703, None),  # 5
    (4.201, 0.398, (1.639, 23.5)),
    (7.413, 0.555, None),
    (-2.35, 0.4, (1.544, 55.9)),
    (-3.173, 0.488, None),
    (-8.155, 0.401, (1.535, 55.7)),  # 10
    (3.656, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.5467, 2.5418e-01, -2.4437e-01, 2.088e-01, -1.8718e-01, 7.7978e-02, -1.8478e-02),
    2: (10.013, -2.354e-01, 6.1158e-01, -1.3574e+00, 2.1793e+00, -1.9165e+00, 6.5028e-01),
    4: (69.603, -2.1386e-01, 8.9229e-01, -1.874e+00, 3.1607e+00, -2.8719e+00, 1.0092e+00),
    5: (10.035, -4.9082e-02, 3.3411e-01, -2.7399e-01, -1.5385e-01, 1.255e+00, -1.3476e+00),
    6: (-24.36, -7.791e-02, -1.2983e-01, 6.0743e-01, -4.4051e-01, 9.1836e-02, 0.0),
    7: (-39.936, -1.6815e-01, -6.1882e-02, 2.4615e-01, 2.0401e-01, -1.8775e-01, 0.0),
    8: (2.2456, 1.0473e-01, -9.0265e-01, 4.739e-01, 1.6123e+00, -2.0464e+00, 6.9585e-01),
    9: (-14.124, 3.4598e-01, -1.0408e+00, 1.3353e+00, -8.4742e-01, 2.641e-01, -3.2895e-02),
    10: (-30.237, 9.1088e-02, -1.3897e-01, 1.1706e-01, -5.3348e-02, 1.2249e-02, -1.154e-03),
    11: (-90.0, -5.8393e-02, 2.9158e-02, -5.8927e-03, -7.2236e-05, -2.6351e-07, 1.7284e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
