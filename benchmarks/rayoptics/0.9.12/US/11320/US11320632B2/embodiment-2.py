"""US11320632B2/embodiment-2: camera lens, 7 elements, 4.31 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.31 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8308, 0.7752, (1.544, 56.1)),  # 1: stop
    (6.2824, 0.0847, None),
    (6.861, 0.2, (1.661, 20.4)),
    (3.258, 0.1828, None),
    (3.2915, 0.3477, (1.544, 56.1)),  # 5
    (3.5544, 0.0538, None),
    (2.8234, 0.23, (1.544, 56.1)),
    (5.1757, 0.4972, None),
    (-1000.0, 0.3274, (1.65, 21.5)),
    (-1000.0, 0.166, None),  # 10
    (1000.0, 0.58, (1.614, 26)),
    (-1000.0, 0.1257, None),
    (1.821, 0.575, (1.537, 55.7)),
    (1.2228, 0.2594, None),
    (0.0, 0.11, (1.518, 64.2)),  # 15
    (0.0, 0.6413, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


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
