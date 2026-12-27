"""US10175458B2/embodiment-1: miniature camera lens, 5 elements, 8.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.7 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.517, 64.2)),  # 1
    (0.0, 0.728, None),
    (0.0, -0.544, None),  # 3: stop
    (2.422, 1.159, (1.545, 56)),
    (-8.705, 0.173, None),  # 5
    (-3.316, 0.44, (1.639, 23.3)),
    (1.952, 0.026, None),
    (1.393, 0.87, (1.66, 20.4)),
    (6.25, 0.209, None),
    (-4.219, 0.387, (1.66, 20.4)),  # 10
    (-11.583, 0.344, None),
    (2.703, 0.358, (1.544, 56)),
    (2.547, 0.3, None),
    (0.0, 5.0, (1.517, 64.2)),
    (0.0, 0.2, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.351, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.17277, -7.5993e-03, 5.735e-03, -4.6931e-03, 1.6438e-03, -2.1852e-04, 0.0),
    5: (5.5236, 2.8237e-02, 5.515e-02, -1.0651e-01, 7.5159e-02, -2.4002e-02, 2.89e-03),
    6: (0.77056, 2.0711e-01, -1.5041e-01, 3.6322e-02, 1.9783e-02, -1.3318e-02, 2.124e-03),
    7: (-0.62812, 8.3297e-02, -9.5206e-02, 2.667e-02, 8.4069e-03, -4.4653e-03, -5.0502e-05),
    8: (-0.4291, -1.2554e-01, 5.4731e-02, -5.7145e-03, -3.4473e-02, 2.6884e-02, -5.847e-03),
    9: (9.8749, -3.5765e-02, -2.9067e-02, 1.3443e-01, -1.6086e-01, 8.3122e-02, -1.3921e-02),
    10: (3.7447, 1.6005e-01, -6.3326e-02, 6.6987e-02, -9.9266e-02, 6.5321e-02, -1.505e-02),
    11: (-90.0, 1.2604e-01, 5.1947e-02, -1.3381e-01, 1.0893e-01, -4.4459e-02, 7.0162e-03),
    12: (-17.624, -7.0369e-02, 2.6102e-02, -5.4556e-02, 5.5006e-02, -2.6435e-02, 4.7166e-03),
    13: (-19.305, -4.1117e-02, -4.1814e-02, 4.2887e-02, -2.4027e-02, 6.8681e-03, -9.0605e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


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
