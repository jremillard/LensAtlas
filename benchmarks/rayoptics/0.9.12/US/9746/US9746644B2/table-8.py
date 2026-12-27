"""US9746644B2/table-8: camera lens, 7 elements, 4.453 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.453 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.89177021, 2.636, (1.723, 37.99)),  # 1
    (8.976606614, 7.006, None),
    (-18.72051019, 2.141, (1.497, 81.61)),
    (10.64835241, 1.886, None),
    (35.05946111, 20.505, (2.001, 29.13)),  # 5
    (-18.14527415, 0.218, None),
    (0.0, -0.168, None),  # 7: stop
    (10.90875419, 8.895, (1.497, 81.61)),
    (-10.45844348, 0.05, None),
    (-10.65150535, 1.389, (2.003, 19.32)),  # 10
    (15.21384764, 0.65, None),
    (21.17229398, 3.618, (1.904, 31.32)),
    (-18.07753423, 3.401, None),
    (10.96193363, 5.584, (2.001, 29.13)),
    (17.86340252, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.916, None),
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
