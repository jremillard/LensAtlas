"""US8711492B2/embodiment-2: wide-angle lens, 6 elements, 3.56 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.56 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-140.265, 1.29, (1.603, 60.6)),  # 1
    (2.531, 1.1, None),
    (8.194, 3.05, (1.847, 23.8)),
    (9.383, 0.27, None),
    (0.0, 0.053, None),  # 5: stop
    (0.0, 2.94, (1.729, 54.7)),
    (-4.788, 0.77, None),
    (18.419, 1.95, (1.729, 54.7)),
    (-13.421, 0.1, None),
    (41.196, 0.6, (1.847, 23.8)),  # 10
    (5.711, 0.01, None),
    (5.714, 3.13, (1.729, 54.7)),
    (-16.692, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 2.816, None),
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
