"""US9746644B2/table-24: camera lens, 7 elements, 4.285 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.285 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.46574314, 4.419, (1.801, 34.97)),  # 1
    (5.930065998, 4.974, None),
    (-10.03338648, 1.436, (1.517, 52.15)),
    (8.211715891, 0.963, None),
    (19.16592746, 1.46, (2.001, 29.13)),  # 5
    (-20.47782682, 5.108, None),
    (0.0, -0.17, None),  # 7: stop
    (22.79714099, 6.805, (1.497, 81.61)),
    (-9.570480436, 0.05, None),
    (25.65755676, 2.386, (1.497, 81.61)),  # 10
    (-12.33592322, 0.702, None),
    (-8.277631083, 0.44, (2.003, 19.32)),
    (-17.93796859, 0.048, None),
    (14.84627122, 3.895, (1.497, 81.61)),
    (-16.98672118, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 6.214, None),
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
