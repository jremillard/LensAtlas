"""US10203484B2/embodiment-3: camera lens, 6 elements, 3.133 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.133 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.06858721, 5.0, (1.592, 67.02)),  # 1
    (4.902623177, 5.083, None),
    (-50.27573594, 1.0, (1.592, 67.02)),
    (5.28482509, 6.289, None),
    (8.156101376, 1.615, (1.834, 37.29)),  # 5
    (-52.15251242, 2.843, None),
    (0.0, 1.008, None),  # 7: stop
    (17.62206835, 1.669, (1.623, 58.12)),
    (-3.569767174, 0.005, None),
    (-3.569767174, 1.0, (2.002, 19.32)),  # 10
    (-9.586705053, 2.701, None),
    (7.668903113, 1.633, (1.589, 61.25)),
    (64.06146642, 1.151, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 3.003, None),  # 15
]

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
