"""US9244256B2/embodiment-3: miniature camera lens, 5 elements, 4.41 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.41 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.291, None),  # 1: stop
    (1.662, 0.586, (1.544, 55.9)),
    (7.837, 0.05, None),
    (3.549, 0.25, (1.64, 23.3)),
    (2.243, 0.584, None),  # 5
    (-5.768, 0.544, (1.544, 55.9)),
    (-2.471, 0.236, None),
    (-0.746, 0.32, (1.64, 23.3)),
    (-1.139, 0.055, None),
    (1.514, 0.832, (1.544, 55.9)),  # 10
    (1.977, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.954, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.48722, 4.3721e-03, 3.7471e-02, -1.0476e-01, 1.2945e-01, -7.4717e-02, 0.0, 0.0),
    3: (-90.0, -1.6923e-01, 3.55e-01, -4.2835e-01, 2.0686e-01, -4.194e-02, 0.0, 0.0),
    4: (-56.347, -6.5447e-02, 1.8948e-01, -7.3237e-02, -2.3819e-01, 2.6846e-01, -7.0669e-02, 0.0),
    5: (-2.8545, -1.8805e-02, 1.6157e-01, -1.4553e-01, 8.6349e-02, -4.9139e-02, 3.8814e-02, 0.0),
    6: (-19.215, -1.0806e-01, -2.5937e-02, 9.9991e-02, -2.1302e-01, 1.0286e-01, 0.0, 0.0),
    7: (-20.13, -2.6242e-01, 8.8475e-02, 7.801e-02, -1.0926e-01, 4.1174e-02, -1.8465e-03, 0.0),
    8: (-4.9678, -5.1339e-01, 8.6528e-01, -1.2807e+00, 1.5717e+00, -1.1453e+00, 4.3591e-01, -6.8449e-02),
    9: (-5.377, -3.7181e-01, 4.971e-01, -5.2372e-01, 4.1116e-01, -1.7921e-01, 3.7988e-02, -3.0491e-03),
    10: (-15.214, -1.1198e-01, -3.5718e-03, 1.7138e-02, -3.7048e-03, 1.2846e-05, 6.9852e-05, -5.6719e-06),
    11: (-3.0271, -1.3597e-01, 5.5435e-02, -1.9596e-02, 5.0413e-03, -8.4298e-04, 7.9329e-05, -3.1166e-06),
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
