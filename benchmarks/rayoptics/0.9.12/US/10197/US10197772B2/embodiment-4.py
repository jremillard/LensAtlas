"""US10197772B2/embodiment-4: miniature camera lens, 5 elements, 5.46 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.46 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.118, 1.0, (1.624, 47.1)),  # 1
    (4.036, 3.165, None),
    (-6.463, 1.308, (1.639, 23.5)),
    (-7.743, 0.156, None),
    (34.494, 5.0, (1.658, 50.9)),  # 5
    (-5.721, 0.365, None),
    (0.0, 3.169, None),  # 7: stop
    (16.763, 1.978, (1.534, 55.9)),
    (-2.494, 0.229, None),
    (-1.708, 0.878, (1.639, 23.5)),  # 10
    (-4.091, 2.011, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 3.335, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-32.23, -1.349e-03, 3.5058e-05, 0.0, 0.0),
    2: (0.037074, -2.318e-03, -9.8229e-05, 0.0, 0.0),
    3: (-0.56011, 2.0429e-03, -3.3147e-06, 0.0, 0.0),
    4: (0.83316, 4.5016e-03, 8.3347e-05, 0.0, 0.0),
    5: (15.854, 1.3789e-03, -3.7333e-05, 0.0, 0.0),
    6: (-0.06332, 4.6908e-04, -2.5934e-06, 0.0, 0.0),
    8: (0.54452, 3.3761e-03, -1.4e-04, 9.0097e-07, 9.2144e-08),
    9: (-7.996, 3.8903e-03, -2.0975e-03, 2.7676e-04, -8.8743e-06),
    10: (-5.4337, 1.5708e-03, -1.1097e-03, 1.9045e-04, -6.5813e-06),
    11: (-23.438, 1.3413e-03, 4.0165e-04, -1.4768e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
