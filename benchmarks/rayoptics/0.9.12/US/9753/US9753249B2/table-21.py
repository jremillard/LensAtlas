"""US9753249B2/table-21: camera lens, 7 elements, 8.2 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.2 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.936, 0.75, (1.606, 43.7)),  # 1
    (7.213, 0.655, None),
    (17.92, 1.682, (1.804, 46.6)),
    (-17.945, 1.671, None),
    (0.0, -0.5, None),  # 5: stop
    (8.492, 5.0, (1.804, 46.6)),
    (8.233, 0.975, None),
    (-18.974, 1.887, (1.741, 52.6)),
    (-7.041, 0.1, None),
    (9.621, 4.282, (1.804, 46.6)),  # 10
    (-5.501, 0.01, (1.514, 38.8)),
    (-5.499, 3.8, (1.847, 23.8)),
    (12.446, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.696, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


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
