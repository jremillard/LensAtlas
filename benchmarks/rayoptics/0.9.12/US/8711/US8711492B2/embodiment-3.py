"""US8711492B2/embodiment-3: wide-angle lens, 6 elements, 3.49 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.49 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (130.058, 1.1, (1.713, 53.9)),  # 1
    (2.51, 1.19, None),
    (7.438, 2.95, (1.847, 23.8)),
    (8.943, 0.28, None),
    (0.0, 0.075, None),  # 5: stop
    (-98.921, 2.51, (1.516, 64.1)),
    (-4.146, 0.17, None),
    (22.698, 1.98, (1.729, 54.7)),
    (-10.791, 0.07, None),
    (33.71, 0.6, (1.847, 23.8)),  # 10
    (5.641, 0.01, None),
    (5.644, 3.38, (1.729, 54.7)),
    (-12.501, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 3.129, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
