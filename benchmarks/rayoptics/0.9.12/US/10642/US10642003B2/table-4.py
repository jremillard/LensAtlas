"""US10642003B2/table-4: camera lens, 7 elements, 4.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.71478323, 4.977, (2.001, 29.13)),  # 1
    (9.527614761, 13.737, None),
    (-14.88061107, 5.0, (2.001, 29.13)),
    (-20.42046946, 10.837, None),
    (182.4762997, 5.0, (1.847, 23.78)),  # 5
    (-46.71963608, 13.902, None),
    (0.0, 0.85, None),  # 7: stop
    (28.60018103, 4.095, (1.834, 37.35)),
    (-35.08507586, 0.323, None),
    (18.25991342, 1.539, (1.609, 46.44)),  # 10
    (-36.99028878, 0.546, None),
    (-18.24574524, 5.0, (2.002, 19.32)),
    (15.33897192, 0.215, None),
    (16.13218937, 4.933, (1.517, 64.2)),
    (-11.24007, 8.664, None),  # 15
    (0.0, 1.0, (1.517, 64.2)),
    (0.0, 1.007, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
