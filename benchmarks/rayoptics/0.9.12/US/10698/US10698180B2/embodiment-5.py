"""US10698180B2/embodiment-5: wide-angle lens, 7 elements, 1.19 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.19 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.584, 1.25, (1.569, 56.1)),  # 1
    (4.979, 2.653, None),
    (22.65, 0.756, (1.544, 55.9)),
    (2.024, 2.608, None),
    (-4.201, 2.738, (1.639, 23.5)),  # 5
    (-4.406, 2.834, None),
    (0.0, -0.156, None),  # 7: stop
    (5.5, 1.205, (1.582, 30.2)),
    (-6.96, 0.521, None),
    (0.0, 0.199, None),  # 10
    (7.796, 1.082, (1.639, 23.5)),
    (0.811, 0.03, (1.485, 53.2)),
    (0.719, 3.38, (1.544, 55.9)),
    (-2.446, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.565, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-9.2975, 1.1185e-03, -8.3316e-05, 5.1278e-06, -7.4638e-08, 0.0),
    4: (-0.48668, -1.4537e-02, 3.4209e-04, -1.301e-04, 1.4429e-06, 0.0),
    5: (-1.0277, -8.1613e-03, 1.2928e-03, 1.5167e-05, -9.288e-06, 0.0),
    6: (-3.5576, -6.9563e-04, 4.9224e-04, 3.895e-05, -9.1898e-06, 0.0),
    8: (5.6129, 1.7466e-02, -8.2354e-04, 1.599e-03, -2.0754e-04, 0.0),
    9: (-22.066, 2.3588e-02, 1.2991e-03, 1.6374e-03, 4.8659e-04, 0.0),
    11: (17.23, -7.6045e-03, -1.0148e-03, 5.1728e-04, -1.436e-04, 0.0),
    12: (-1.1367, -1.7334e-01, 1.3702e-01, -5.5361e-02, 1.0652e-02, -7.7598e-04),
    13: (-0.87358, -4.6296e-01, 3.4322e-01, -1.4988e-01, 3.0871e-02, -2.6199e-03),
    14: (-1.5856, 1.2594e-02, -1.838e-03, 1.269e-04, -5.2033e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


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
