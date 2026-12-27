"""US10795123B2/embodiment-8: wide-angle lens, 6 elements, 1.08 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.08 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.027, 1.45, (1.804, 46.6)),  # 1
    (4.815, 2.448, None),
    (-9.796, 1.849, (1.544, 55.9)),
    (3.76, 2.968, None),
    (-33.303, 3.5, (1.639, 23.5)),  # 5
    (-5.06, 2.649, None),
    (0.0, 0.066, None),  # 7: stop
    (3.552, 3.129, (1.544, 55.9)),
    (-0.883, 0.03, (1.485, 53.2)),
    (-0.874, 0.734, (1.639, 23.5)),  # 10
    (-2.391, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 1.082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-99.0, 1.1303e-02, -7.9505e-04, 3.9757e-05, -1.3604e-06, 1.7841e-08),
    4: (-1.639, 2.3514e-02, -1.1352e-04, -4.3422e-04, 3.6166e-05, -8.2585e-07),
    5: (89.134, -1.4624e-03, 2.5245e-05, -3.0266e-06, 1.6269e-06, 0.0),
    6: (-1.5829, 1.8586e-04, 7.3599e-05, -1.6397e-06, 1.0551e-06, 0.0),
    8: (0.031272, 6.544e-03, -4.0833e-03, 4.9814e-03, -1.8274e-03, 0.0),
    9: (-0.64136, -3.2261e-01, 4.9255e-01, -1.794e-01, -2.9755e-02, 2.5476e-02),
    10: (-0.81445, -2.0461e-01, 2.2445e-01, -6.2575e-02, -1.7054e-02, 9.3746e-03),
    11: (-1.5964, -5.5284e-04, 8.5656e-03, -1.6211e-03, 1.785e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
