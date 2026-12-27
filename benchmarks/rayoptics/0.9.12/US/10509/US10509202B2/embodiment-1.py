"""US10509202B2/embodiment-1: wide-angle lens, 6 elements, 1.55 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.55 / 1.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.183, 1.327, (1.771, 43.9)),  # 1
    (3.451, 1.637, None),
    (22.525, 0.493, (1.536, 55.9)),
    (1.96, 0.845, None),
    (2.705, 0.46, (1.637, 20.4)),  # 5
    (20.544, 1.428, None),
    (-1.49, 0.582, (1.536, 55.9)),
    (-2.169, -0.135, None),
    (0.0, 0.204, None),  # 9: stop
    (2.754, 1.429, (1.619, 23.5)),  # 10
    (-3.34, 1.566, None),
    (8.398, 1.493, (1.619, 23.3)),
    (5.824, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.311, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-4.1181, -4.0784e-02, 2.5304e-02, -7.2106e-03, 1.2653e-03, -1.2484e-04, 5.0246e-06, 0.0),
    4: (-3.1324, -6.2406e-02, 3.2654e-02, -1.005e-02, 2.8497e-03, -5.6898e-04, 4.5851e-05, 0.0),
    5: (-4.519, -1.8082e-02, -3.1486e-02, 8.2836e-03, 1.1642e-03, -4.7918e-04, 3.3148e-05, 0.0),
    6: (55.834, -1.1427e-02, -1.778e-02, 4.6538e-03, 8.1991e-04, -1.9275e-04, 0.0, 0.0),
    7: (-0.49576, 1.2222e-01, -9.8368e-02, 7.0601e-02, -3.6301e-02, 1.1079e-02, -1.3195e-03, 0.0),
    8: (-2.5796, -6.3781e-03, -1.638e-02, 1.4153e-02, -5.6254e-03, 1.1038e-03, 3.7314e-05, 0.0),
    10: (-3.0039, -4.4136e-02, 2.1524e-02, -9.7066e-03, 3.2697e-03, -4.8148e-04, 2.703e-05, 0.0),
    11: (-0.77049, -1.6306e-02, 5.3716e-03, -4.8532e-03, 3.1046e-03, -9.1307e-04, 1.1444e-04, 0.0),
    12: (7.0839, -5.3749e-02, 2.5257e-02, -1.6539e-02, 3.4772e-03, 1.8494e-03, -9.7772e-04, 1.2038e-04),
    13: (1.6052, -7.6762e-02, 3.6102e-02, -1.6682e-02, 2.4954e-03, 8.5346e-04, -3.5115e-04, 3.4033e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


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
