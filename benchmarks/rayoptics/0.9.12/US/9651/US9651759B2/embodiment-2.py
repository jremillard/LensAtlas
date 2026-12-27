"""US9651759B2/embodiment-2: miniature camera lens, 6 elements, 3.62 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.62 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.894, 0.5, (1.535, 55.7)),  # 1
    (-28.073, 0.184, None),
    (0.0, 0.1, None),  # 3: stop
    (2.148, 0.435, (1.544, 55.9)),
    (107.532, 0.1, None),  # 5
    (2.339, 0.18, (1.64, 23.3)),
    (1.43, 0.31, None),
    (6.994, 0.685, (1.535, 55.7)),
    (-2.533, 0.383, None),
    (-0.742, 0.398, (1.64, 23.3)),  # 10
    (-1.152, 0.039, None),
    (1.457, 0.84, (1.535, 55.7)),
    (1.318, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.296, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-85.752, -5.1192e-02, 1.6728e-02, -9.8534e-03, 1.0658e-02, -5.4528e-03, 9.7489e-04, 0.0),
    2: (20.0, -1.1959e-01, 9.0932e-02, -3.8656e-02, 7.4377e-03, 0.0, 0.0, 0.0),
    4: (-4.9562, -4.9836e-02, -6.3724e-02, 1.2643e-01, -1.4463e-01, 0.0, 0.0, 0.0),
    5: (20.0, -1.3239e-01, 7.0446e-02, -6.3512e-02, -6.2667e-02, 5.774e-02, -3.6405e-02, 0.0),
    6: (-22.411, -7.7837e-02, 1.4401e-01, -2.409e-02, -1.1692e-01, 4.9957e-02, 7.8168e-03, 0.0),
    7: (-8.0516, 3.7444e-02, -1.2653e-03, 1.0769e-01, -1.8716e-01, 1.072e-01, -2.2683e-02, 0.0),
    8: (17.849, -4.5183e-02, 4.7386e-03, 6.2682e-03, -2.6738e-02, -1.4501e-02, 6.419e-02, -3.1162e-02),
    9: (2.2441, 2.6456e-02, -5.612e-03, 1.3092e-02, 1.2086e-02, -1.1219e-02, 4.6114e-03, 0.0),
    10: (-3.5095, -6.2446e-02, -2.3088e-02, 1.2152e-01, -4.4737e-02, -6.5158e-03, 3.1235e-03, 3.1958e-04),
    11: (-0.75475, 1.139e-01, -4.3838e-02, 2.2547e-02, 1.0067e-02, -2.9861e-03, -2.5929e-03, 7.5978e-04),
    12: (-9.2681, -1.6262e-01, 6.5272e-02, -4.2753e-02, 2.0539e-02, -5.9317e-03, 8.6375e-04, -5.3654e-05),
    13: (-4.5579, -7.6758e-02, 2.8945e-02, -1.0156e-02, 2.4107e-03, -3.8175e-04, 3.4666e-05, -1.3886e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
