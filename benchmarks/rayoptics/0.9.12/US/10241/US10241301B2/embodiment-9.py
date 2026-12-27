"""US10241301B2/embodiment-9: wide-angle lens, 7 elements, 1.68 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.68 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-119.108, 0.812, (1.799, 42.3)),  # 1
    (2.657, 0.788, None),
    (8.343, 2.449, (1.564, 60.8)),
    (2.58, 0.718, None),
    (3.218, 2.227, (1.847, 23.8)),  # 5
    (2.363, 0.35, None),
    (0.0, 0.02, None),  # 7: stop
    (3.34, 1.965, (1.804, 46.5)),
    (-4.757, 0.442, None),
    (6.89, 2.147, (1.678, 55.2)),  # 10
    (-1.669, 0.01, (1.514, 38.8)),
    (-1.669, 1.039, (1.847, 23.8)),
    (-4.581, 0.862, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.847, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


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
