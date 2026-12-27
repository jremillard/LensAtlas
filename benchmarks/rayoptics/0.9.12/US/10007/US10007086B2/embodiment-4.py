"""US10007086B2/embodiment-4: wide-angle lens, 10 elements, 3.79 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.79 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.137, 0.8, (1.702, 41.1)),  # 1
    (3.059, 1.2, None),
    (14.776, 0.6, (1.834, 37.2)),
    (6.614, 0.01, (1.514, 38.8)),
    (6.621, 2.66, (1.959, 17.5)),  # 5
    (-21.182, 0.33, None),
    (0.0, 0.1, None),  # 7: stop
    (14.461, 1.83, (1.804, 46.6)),
    (-5.607, 0.01, (1.514, 38.8)),
    (-5.599, 0.6, (1.959, 17.5)),  # 10
    (12.369, 0.38, None),
    (-25.462, 2.29, (1.804, 46.6)),
    (-5.604, 0.1, None),
    (36.801, 1.53, (1.804, 46.6)),
    (-14.015, 0.1, None),  # 15
    (6.143, 2.44, (1.678, 55.3)),
    (6.118, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.019, None),
]

ELEMENTS = {1: 1, 2: 3, 4: 5, 5: 8, 7: 10, 8: 12, 9: 14, 10: 16}  # number: front surface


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
