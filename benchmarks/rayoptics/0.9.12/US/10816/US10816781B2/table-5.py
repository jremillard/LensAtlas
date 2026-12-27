"""US10816781B2/table-5: zoom lens, 16 elements, 4.43 to 310.1 mm, f/2.52 to 5.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.51999, 0.75, 47.5274, 2.92278, 5.0, 5.25664, 0.398742),
    2: (37.064, 5.81666, 30.71122, 8.76826, 35.9087, 8.0, 2.71478, 0.395142),
    3: (310.1, 5.6272, 94.88378, 1.87939, 20.00918, 18.01274, 0.3, 0.431937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.1647, -4.6313e-05, -3.6242e-07, 2.9634e-09, 0.0),
    18: (0.0, 6.7198e-05, -4.0471e-07, 1.0833e-08, -6.1745e-11),
    27: (-1.5478, 2.257e-05, -1.3489e-06, 4.5185e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (332.6865, 2.3, (1.788, 47.35)),  # 1
        (68.7077, 7.9529, (1.437, 95.1)),
        (-792.4624, 0.1, None),
        (75.9597, 6.6, (1.4978, 82.57)),
        (1080.6696, 0.1, None),  # 5
        (95.1129, 5.2, (1.4978, 82.57)),
        (572.0061, d7, None),
        (52.5449, 1.0, (1.8348, 42.73)),
        (11.4702, 5.7, None),
        (-19.4639, 0.8, (1.816, 46.59)),  # 10
        (-138.4066, 0.1, None),
        (25.9493, 2.6314, (1.9459, 17.98)),
        (-143.3398, 1.5, None),
        (-21.1331, 0.7, (1.713, 53.94)),
        (85.8491, d15, None),  # 15
        (0.0, 0.1, None),  # 16: stop
        (9.3923, 3.0788, (1.5533, 71.68)),
        (-154.0447, 2.1252, None),
        (20.7239, 1.0, (1.9108, 35.25)),
        (8.2675, 2.0, None),  # 20
        (10.2754, 0.5, (1.7859, 44.17)),
        (7.9325, 4.0, (1.4875, 70.32)),
        (-26.6811, d23, None),
        (44.3901, 2.2259, (1.5317, 48.78)),
        (-233.6852, 0.5, (1.4978, 82.57)),  # 25
        (12.9802, d26, None),
        (17.9809, 2.2407, (1.5891, 61.15)),
        (-20.0, 0.5, (1.7174, 29.57)),
        (-147.4991, d29, None),
        (0.0, 0.21, (1.5168, 63.88)),  # 30
        (0.0, 0.85, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d33, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
