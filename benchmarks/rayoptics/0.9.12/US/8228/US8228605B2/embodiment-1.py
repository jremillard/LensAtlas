"""US8228605B2/embodiment-1: zoom lens, 17 elements, 71.75 to 292.5 mm, f/4.1 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d10, d16, d30
    1: (71.75, 4.1, 3.3174, 42.3914, 3.0, 39.519143),
    2: (150.0, 4.95, 30.2493, 22.9397, 4.6539, 57.319971),
    3: (292.5, 5.75, 48.9533, 2.0, 10.9622, 71.958287),
}


def rows(d5, d10, d16, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2896.6252, 3.1, (1.48749, 70.2)),  # 1
        (-274.9662, 17.2354, None),
        (71.4852, 1.5, (1.79414, 31.6)),
        (50.1146, 8.5, (1.497, 81.5)),
        (-698.1774, d5, None),  # 5
        (-164.7631, 1.2, (1.7725, 49.6)),
        (55.0908, 4.005, None),
        (-46.0129, 1.2, (1.63065, 61.7)),
        (61.9044, 3.7852, (1.84666, 23.8)),
        (-352.9523, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (132.7141, 4.0012, (1.618, 63.4)),
        (-108.062, 0.2, None),
        (52.7333, 6.5539, (1.497, 81.5)),
        (-52.3709, 1.0, (1.87165, 33.5)),  # 15
        (4415.1572, d16, None),
        (36.8584, 5.4137, (1.48749, 70.2)),
        (-236.4356, 1.0, (1.87254, 38.4)),
        (192.3125, 4.4462, None),
        (74.3067, 3.7217, (1.497, 81.6)),  # 20
        (-136.7264, 10.6574, None),
        (143.809, 2.8015, (1.84344, 23.9)),
        (-52.1633, 1.0, (1.85509, 42.5)),
        (33.8334, 8.993, None),
        (62.0252, 2.9514, (1.66352, 32.9)),  # 25
        (6375.8434, 8.0674, None),
        (-20.1243, 1.5, (1.883, 40.8)),
        (-48.6288, 0.2192, None),
        (112.3323, 3.8777, (1.52933, 60)),
        (-87.1212, d30, None),  # 30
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
