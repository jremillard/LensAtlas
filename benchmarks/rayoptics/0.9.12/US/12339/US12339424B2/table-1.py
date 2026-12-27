"""US12339424B2/table-1: camera lens, 8 elements, 8.155 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.155 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.234, 1.202, (1.546, 56)),  # 1: stop
    (26.65, 0.04, None),
    (9.269, 0.285, (1.644, 23.5)),
    (4.164, 0.451, None),
    (13.849, 0.505, (1.537, 55.7)),  # 5
    (94.75, 0.331, None),
    (418.688, 0.564, (1.644, 23.5)),
    (98.526, 0.737, None),
    (-33.561, 0.431, (1.546, 56)),
    (-26.31, 0.385, None),  # 10
    (14.163, 0.452, (1.57, 37.4)),
    (4.607, 0.174, None),
    (2.377, 0.55, (1.546, 56)),
    (21.284, 0.604, None),
    (39.157, 0.52, (1.537, 55.7)),  # 15
    (2.755, 1.583, None),
    (0.21, 1.518, None),
    (0.375, -1.006742, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
