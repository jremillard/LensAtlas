"""US9195030B2/embodiment-5: miniature camera lens, 6 elements, 4.03 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.03 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.349, None),  # 1: stop
    (1.621, 0.414, (1.544, 55.9)),
    (1.99, 0.228, None),
    (1.946, 0.372, (1.544, 55.9)),
    (3.309, 0.102, None),  # 5
    (12.664, 0.377, (1.544, 55.9)),
    (-2.774, 0.158, None),
    (-1.353, 0.763, (1.632, 23.4)),
    (-3.957, 0.101, None),
    (2.152, 0.578, (1.535, 55.7)),  # 10
    (7.396, 0.656, None),
    (6.698, 0.53, (1.535, 55.7)),
    (1.708, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.313, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.9146, -3.8249e-02, -5.6473e-02, 3.0402e-01, -6.6615e-01, 6.3424e-01, -2.3915e-01, 0.0),
    3: (1.5819, -1.1023e-01, 4.0095e-02, 3.3693e-02, -2.2733e-01, 2.6822e-01, -1.5808e-01, 0.0),
    4: (-7.8084, -2.6829e-02, -5.6599e-02, -1.7077e-01, 3.6972e-01, -5.24e-01, 2.1499e-01, 0.0),
    5: (-17.591, -7.8868e-02, -3.253e-01, 3.5502e-01, -6.0426e-01, 6.8518e-01, -2.4923e-01, 0.0),
    6: (-50.0, -9.6449e-02, -1.31e-01, -2.7277e-01, 5.0243e-01, -6.9588e-02, -9.2193e-02, 0.0),
    7: (-3.5493, -5.4217e-02, -1.1104e-01, -1.3593e-02, 3.5445e-01, -3.8754e-01, 1.3716e-01, 0.0),
    8: (-0.63233, 8.8445e-02, -1.9183e-01, 4.008e-01, -3.9576e-01, 2.2467e-01, -5.2511e-02, 0.0),
    9: (2.2743, -1.0749e-01, 1.9455e-01, -1.6576e-01, 1.1017e-01, -3.9367e-02, 5.3425e-03, 0.0),
    10: (-15.695, 3.3079e-03, -3.0099e-02, 1.9885e-02, -6.4615e-03, 5.6136e-04, 1.5143e-04, -3.3605e-05),
    11: (-5.7995, 3.235e-02, -4.6618e-02, 2.6195e-02, -8.2183e-03, 1.4052e-03, -1.1899e-04, 3.6641e-06),
    12: (-14.373, -2.0307e-01, 1.2727e-01, -5.7878e-02, 1.7098e-02, -2.9112e-03, 2.6065e-04, -9.6125e-06),
    13: (-7.1181, -1.0076e-01, 5.6468e-02, -2.2205e-02, 5.5451e-03, -8.6033e-04, 7.407e-05, -2.6572e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
