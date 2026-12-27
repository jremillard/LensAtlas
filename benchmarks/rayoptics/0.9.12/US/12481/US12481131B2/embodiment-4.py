"""US12481131B2/embodiment-4: wide-angle lens, 8 elements, 3.73 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.73 / 1.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.04, 1.0, (1.62, 60.3)),  # 1
    (3.19, 2.478, None),
    (9.89, 1.442, (1.686, 18.4)),
    (15.07, 1.353, None),
    (-5.03, 1.252, (1.804, 46.6)),  # 5
    (-4.88, 0.236, None),
    (0.0, -0.136, None),  # 7: stop
    (11.67, 2.161, (1.804, 46.6)),
    (-7.0, 0.25, None),
    (-11.07, 0.6, (1.923, 18.9)),  # 10
    (24.65, 0.1, None),
    (6.67, 2.217, (1.729, 54.7)),
    (-16.55, 0.05, None),
    (18.13, 0.6, (1.534, 56)),
    (13.19, 1.198, None),  # 15
    (-14.65, 0.65, (1.639, 23.5)),
    (-38.21, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.852, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.93287, 1.7205768e-03, 1.8634657e-05, 3.2623922e-05, -6.2296147e-06, 4.7127648e-07, -1.3511912e-08),
    4: (24.0033, 3.692328e-03, 2.0126025e-04, 6.6030944e-06, 2.6585934e-06, -6.9690721e-07, 1.1893762e-08),
    14: (-0.474574, 2.3698629e-03, -1.8399681e-04, 8.125637e-05, -8.6098867e-06, 2.2145308e-07, 0.0),
    15: (-29.7009, 2.6516793e-03, -3.5330702e-04, 1.0779027e-04, -4.8793368e-06, -3.130454e-07, 0.0),
    16: (19.8974, -1.1974569e-02, -3.3646251e-04, 2.9669116e-04, -5.3688156e-06, -3.2127156e-06, 1.9921297e-07),
    17: (69.6791, -5.8920556e-03, -2.1419215e-04, 3.6165869e-04, -4.4956372e-05, 2.615479e-06, -7.3206116e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
