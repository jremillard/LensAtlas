"""US12270973B2/embodiment-4: camera lens, 7 elements, 3.369 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 5000.0
STOP = 5
EPD = 3.369 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.13726392, 1.0, (1.755, 52.32)),  # 1
    (2.778329129, 1.769, None),
    (10.83042628, 2.73, (1.946, 17.94)),
    (9.333586527, 0.185, None),
    (0.0, 0.13, None),  # 5: stop
    (-81.24010171, 5.0, (1.593, 68.34)),
    (-5.553178922, 0.06, None),
    (14.38931727, 2.077, (1.835, 42.73)),
    (-22.0791214, 1.049, None),
    (11.24981742, 1.144, (1.946, 17.94)),  # 10
    (4.786488409, 0.001, None),
    (4.786488409, 2.624, (1.593, 68.34)),
    (50.0, 0.05, None),
    (11.24043879, 2.033, (1.835, 42.73)),
    (20.92902617, 0.348, None),  # 15
    (0.0, 0.55, (1.517, 64.17)),
    (0.0, 2.45, None),
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
