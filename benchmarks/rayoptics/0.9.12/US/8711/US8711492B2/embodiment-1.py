"""US8711492B2/embodiment-1: wide-angle lens, 6 elements, 3.48 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.48 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.582, 1.1, (1.697, 55.5)),  # 1
    (2.518, 1.205, None),
    (7.994, 2.939, (1.847, 23.8)),
    (9.529, 0.265, None),
    (0.0, 0.059, None),  # 5: stop
    (-308.743, 2.73, (1.516, 64.1)),
    (-4.399, 0.1, None),
    (28.521, 1.998, (1.729, 54.7)),
    (-9.833, 0.07, None),
    (25.376, 0.6, (1.847, 23.8)),  # 10
    (5.638, 0.01, None),
    (5.638, 3.225, (1.729, 54.7)),
    (-15.157, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 3.34, None),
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
