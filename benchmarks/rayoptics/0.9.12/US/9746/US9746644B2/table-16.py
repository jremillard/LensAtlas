"""US9746644B2/table-16: camera lens, 7 elements, 3.835 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.835 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.3303477, 1.567, (1.801, 34.97)),  # 1
    (7.201526838, 5.554, None),
    (-14.97872833, 1.605, (1.517, 64.2)),
    (8.900238667, 1.591, None),
    (21.49737805, 15.387, (2.001, 29.13)),  # 5
    (-15.1552055, 0.958, None),
    (0.0, -0.908, None),  # 7: stop
    (7.759056776, 7.244, (1.497, 81.61)),
    (-6.759201894, 0.05, None),
    (-6.877606035, 0.865, (2.003, 19.32)),  # 10
    (12.63686271, 0.764, None),
    (0.0, 1.277, (2.001, 29.13)),
    (-11.578229, 1.543, None),
    (10.74721896, 3.522, (1.749, 35.28)),
    (-68.76326554, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.698, None),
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
