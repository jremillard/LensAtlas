"""US10520704B2/embodiment-13: miniature camera lens, 6 elements, 4.91 mm, f/1.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.91 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.685, 2.188, (1.883, 40.8)),  # 1
    (-6.436, 1.759, None),
    (-4.613, 1.2, (1.671, 19.5)),
    (-29.55, 0.577, None),
    (-7.098, 1.342, (1.671, 19.5)),  # 5
    (-4.554, -0.5, None),
    (0.0, 0.892, None),  # 7: stop
    (-35.286, 1.604, (1.534, 55.9)),
    (-6.39, 2.597, None),
    (4.284, 3.285, (1.534, 55.9)),  # 10
    (-2.67, 0.234, None),
    (-1.613, 1.086, (1.671, 19.5)),
    (-5.253, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.2836, 1.2146e-03, -7.5021e-05, 1.9047e-06, 0.0),
    2: (-8.6845, 1.601e-03, -1.5249e-04, 5.3292e-06, 0.0),
    3: (-9.0513, -2.612e-03, 2.5919e-04, 3.1332e-05, 0.0),
    4: (59.745, 4.4887e-03, 6.2599e-04, 7.0534e-05, 0.0),
    5: (9.3818, -3.4946e-03, 1.4167e-03, -8.257e-05, 0.0),
    6: (0.015863, -9.4626e-04, 4.7852e-04, -5.0379e-05, 0.0),
    8: (99.0, -3.9721e-03, 1.6255e-04, -4.4131e-06, 0.0),
    9: (2.5704, -7.3677e-03, 3.7219e-04, -1.473e-05, 0.0),
    10: (-0.077425, -4.0832e-03, -2.8585e-05, 2.1573e-05, -1.1332e-06),
    11: (-7.9331, -8.2878e-03, 7.9719e-04, -2.8435e-05, 2.4806e-07),
    12: (-4.0841, 4.0676e-03, -1.0176e-03, 9.1439e-05, -2.6786e-06),
    13: (-30.253, 1.8357e-02, -2.1162e-03, 1.1719e-04, -1.2573e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
