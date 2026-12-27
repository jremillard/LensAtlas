"""US9235032B1/embodiment-6: miniature camera lens, 6 elements, 4.67 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.67 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.312, None),  # 1: stop
    (2.281, 0.865, (1.535, 56.3)),
    (-60.899, 0.099, None),
    (17.618, 0.26, (1.634, 23.8)),
    (3.359, 0.452, None),  # 5
    (10.939, 0.661, (1.535, 56.3)),
    (-11.231, 0.571, None),
    (-3.19, 0.76, (1.535, 56.3)),
    (-1.502, 0.05, None),
    (11.272, 0.585, (1.583, 30.2)),  # 10
    (5.458, 0.481, None),
    (-35.193, 0.36, (1.535, 55.7)),
    (2.393, 0.56, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.145, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.2494, 3.7477e-02, -5.1663e-03, 1.8766e-03, -2.9941e-04, 3.651e-04, -3.8266e-04, 0.0, 0.0),
    3: (-10.0, -3.5605e-03, 2.4576e-02, -2.4624e-02, 4.5237e-03, 1.1068e-05, -3.5608e-05, 0.0, 0.0),
    4: (-10.0, -3.6794e-02, 7.246e-02, -9.0002e-02, 7.2351e-02, -4.4981e-02, 1.654e-02, -2.3444e-03, 0.0),
    5: (-15.0, 1.1816e-02, 3.2424e-02, -3.1626e-02, 1.2594e-02, 1.136e-03, -2.6535e-03, 8.0491e-04, 0.0),
    6: (-9.2121, -3.7835e-02, 2.3505e-03, -1.2028e-02, 5.1466e-03, -2.091e-03, 7.1265e-05, 0.0, 0.0),
    7: (-9.1979, -3.5274e-02, -1.2195e-03, -4.1028e-03, 3.3511e-04, 2.8368e-05, -1.7547e-05, 0.0, 0.0),
    8: (1.5704, -1.3714e-02, 2.4149e-03, 4.8514e-03, -6.0802e-04, -2.5653e-05, -4.8723e-07, 0.0, 0.0),
    9: (-0.68944, 4.4094e-02, -2.3013e-02, 1.3918e-02, -2.5749e-03, 1.3808e-04, 4.1808e-07, 0.0, 0.0),
    10: (-7.7041, -1.4684e-02, -4.8968e-04, 2.6387e-04, -1.5154e-04, -3.5822e-06, 1.7822e-06, 0.0, 0.0),
    11: (-90.0, 1.2061e-02, -4.9723e-03, 4.0559e-04, -2.1133e-05, 1.271e-06, -6.5946e-08, 0.0, 0.0),
    12: (-4.6956, -3.6307e-02, 1.7122e-02, -6.1595e-03, 1.2713e-03, -1.4379e-04, 8.4843e-06, -2.1204e-07, 0.0),
    13: (-3.96, -4.1773e-02, 1.29e-02, -3.3473e-03, 5.8645e-04, -6.8133e-05, 5.0227e-06, -2.0923e-07, 3.6533e-09),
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
