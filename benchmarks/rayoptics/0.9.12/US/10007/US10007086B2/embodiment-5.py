"""US10007086B2/embodiment-5: wide-angle lens, 10 elements, 3.79 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.79 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.995, 0.8, (1.652, 58.5)),  # 1
    (2.97, 1.1, None),
    (20.068, 0.6, (1.648, 33.8)),
    (6.556, 0.01, (1.514, 38.8)),
    (6.564, 2.75, (1.923, 18.9)),  # 5
    (-19.242, 0.23, None),
    (0.0, 0.1, None),  # 7: stop
    (16.577, 1.83, (1.804, 46.6)),
    (-5.398, 0.01, (1.514, 38.8)),
    (-5.402, 0.6, (1.959, 17.5)),  # 10
    (13.216, 0.36, None),
    (-26.451, 2.32, (1.804, 46.6)),
    (-5.584, 0.1, None),
    (37.512, 1.51, (1.804, 46.6)),
    (-14.223, 0.1, None),  # 15
    (6.463, 2.48, (1.697, 55.5)),
    (6.525, 1.5, None),
    (0.0, 0.8, (1.517, 64.2)),
    (0.0, 1.716, None),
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
