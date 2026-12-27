"""US10520704B2/embodiment-7: camera lens, 6 elements, 6.08 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.08 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.397, 2.89, (1.804, 46.5)),  # 1
    (-15.455, 1.056, None),
    (-2.41, 1.0, (1.639, 23.5)),
    (-3.784, 0.08, None),
    (22.843, 2.42, (1.804, 46.5)),  # 5
    (-10.899, -0.258, None),
    (0.0, 0.358, None),  # 7: stop
    (3.522, 1.008, (1.534, 55.9)),
    (3.973, 2.29, None),
    (0.0, 0.231, None),  # 10
    (8.798, 3.114, (1.534, 55.9)),
    (-2.564, 0.182, None),
    (-1.778, 1.03, (1.639, 23.5)),
    (-4.34, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.995, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.0043, 2.915e-03, -6.1768e-05, 0.0, 0.0),
    4: (-1.9369, 3.9879e-03, -5.8884e-05, 0.0, 0.0),
    8: (-0.88468, -2.4779e-03, -2.7146e-06, 0.0, 0.0),
    9: (0.23993, -5.069e-03, -1.4755e-04, 0.0, 0.0),
    11: (4.8852, -6.4658e-04, -1.0989e-04, -2.5722e-05, 1.7073e-06),
    12: (-4.0436, -9.0838e-03, 1.3464e-03, -1.1002e-04, 3.8049e-06),
    13: (-2.6916, 2.7511e-03, -7.5227e-05, 7.1937e-06, -4.7363e-07),
    14: (-8.5769, 9.3168e-03, -5.1578e-04, 1.4179e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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
