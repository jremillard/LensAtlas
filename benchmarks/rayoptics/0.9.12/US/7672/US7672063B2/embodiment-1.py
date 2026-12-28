"""US7672063B2/embodiment-1: zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.28 to 5.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d30, d36
    1: (10.51, 3.28, 1.3, 23.6285, 6.6447, 7.5, 0.5),
    2: (26.5, 4.21, 11.3721, 9.3108, 3.5657, 24.8227, 0.5001),
    3: (70, 5.68, 25.3721, 3.2698, 1.404, 44.1431, 0.5),
    4: (107.09, 5.96, 31.5703, 1.3, 0.5, 47.5279, 0.5),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (-2.2807, 0.00015442, -3.9805e-07, 2.0078e-09, -3.0622e-12),
    21: (0.5135, -4.1888e-05, -4.357e-07, -1.2708e-09, 4.6435e-11),
    23: (7.5733, 0.00018664, 1.2542e-06, -1.7918e-08, 4.8392e-10),
}  # fmt: skip


def rows(d5, d13, d21, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.7179, 1.2, (1.94594, 17.98)),  # 1
        (43.838, 4.6, (1.497, 81.54)),
        (-367.5545, 0.5, None),
        (39.5427, 2.7, (1.6516, 58.55)),
        (80.5219, d5, None),  # 5
        (-1072.9737, 1.0, (1.75512, 45.6)),
        (11.4869, 3.5, None),
        (-129.1434, 0.85, (1.755, 52.32)),
        (16.0558, 0.1, None),
        (15.7169, 3.83, (1.8081, 22.76)),  # 10
        (-40.6186, 0.45, None),
        (-29.167, 0.85, (1.72916, 54.68)),
        (37.3505, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (20.4345, 2.4, (1.603, 65.44)),  # 15
        (-23.7829, 0.15, None),
        (67.0784, 3.1, (1.497, 81.54)),
        (-13.2031, 0.8, (1.883, 40.76)),
        (464.3896, 1.39, None),
        (-11.0324, 1.01, (1.8061, 40.73)),  # 20
        (-15.5968, d21, None),
        (18.1935, 2.98, (1.60602, 57.44)),
        (-22.9294, 0.55, None),
        (21.3242, 2.66, (1.603, 65.44)),
        (-27.0468, 0.8, (1.7725, 49.6)),  # 25
        (12.6639, 12.09, None),
        (80.9271, 2.51, (1.48749, 70.23)),
        (-29.6374, 1.01, None),
        (-16.8042, 0.8, (1.94594, 17.98)),
        (-18.2129, d30, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
