"""US12422646B2/table-2: camera lens, 7 elements, 2.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.5, 1.05, (1.531, 55.7)),  # 1
    (3.188, 2.25, None),
    (-33.203, 0.75, (1.544, 56)),
    (3.022, 0.661, None),
    (8.102, 3.4, (1.632, 23)),  # 5
    (-11.389, 0.22, None),
    (-23.59, 0.95, (1.632, 23)),
    (10.23, 0.14, None),
    (0.0, 0.2, None),  # 9: stop
    (6.945, 2.215, (1.497, 81.5)),  # 10
    (-4.133, 0.1, None),
    (4.121, 2.411, (1.531, 55.7)),
    (-4.222, 0.1, None),
    (-3.729, 0.95, (1.632, 23)),
    (-26.01, 1.0, None),  # 15
    (0.0, 0.8, (1.517, 64.1)),
    (0.0, 1.926, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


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
