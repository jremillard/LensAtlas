"""US9581791B1/embodiment-5: camera lens, 6 elements, 2.621 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.621 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.96636309, 2.0, (1.835, 42.7)),  # 1
    (5.653617366, 5.119, None),
    (25.92500341, 1.017, (1.835, 42.7)),
    (4.558423113, 5.0, None),
    (7.422119846, 1.582, (1.846, 24.57)),  # 5
    (252.7484919, 3.468, None),
    (0.0, 0.523, None),  # 7: stop
    (21.77183468, 1.966, (1.669, 49.37)),
    (-2.957683742, 0.5, (1.847, 23.8)),
    (-10.53741358, 0.1, None),  # 10
    (10.80776185, 2.286, (1.517, 64.13)),
    (-13.99698006, 3.955, None),
    (0.0, 1.5, (1.517, 64.13)),
    (0.0, 1.043, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 9, 6: 11}  # number: front surface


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
