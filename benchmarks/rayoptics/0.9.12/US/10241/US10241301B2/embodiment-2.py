"""US10241301B2/embodiment-2: wide-angle lens, 7 elements, 2.11 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.11 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.618, 0.8, (1.718, 54.5)),  # 1
    (2.13, 1.84, None),
    (3.606, 1.53, (1.657, 32.3)),
    (2.461, 0.28, None),
    (9.12, 1.04, (1.821, 23.8)),  # 5
    (0.0, 0.15, None),
    (0.0, 0.55, None),  # 7: stop
    (0.0, 2.34, (1.79, 46.5)),
    (-3.817, 0.4, None),
    (5.577, 2.29, (1.668, 55.2)),  # 10
    (-3.59, 0.01, (1.503, 38.8)),
    (-3.585, 0.6, (1.821, 23.8)),
    (-20.509, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.067, None),  # 15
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
