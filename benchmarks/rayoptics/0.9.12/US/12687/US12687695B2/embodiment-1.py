"""US12687695B2/embodiment-1: camera lens, 12 elements, 36.004 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 36.004 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.2, 3.44, (1.7725, 49.6)),  # 1: stop
    (342.44, 3.28, None),
    (-183.06, 1.1, (1.5163, 64.14)),
    (22.28, 11.6, None),
    (-22.28, 3.5, (1.6201, 36.43)),  # 5
    (45.76, 0.0, None),
    (45.76, 11.2, (1.5928, 68.62)),
    (-32.96, 0.5, None),
    (-41.59, 2.27, (1.6134, 44.27)),
    (67.87, 0.0, None),  # 10
    (67.87, 10.17, (1.5928, 68.62)),
    (-46.88, 1.16, None),
    (69.89, 7.4, (1.8052, 25.46)),
    (-180.76, 1.74, None),
    (70.94, 3.5, (1.6134, 44.27)),  # 15
    (34.12, 0.0, None),
    (34.12, 9.69, (1.497, 81.61)),
    (-494.72, 0.35, None),
    (39.2, 12.0, (1.5928, 68.62)),
    (-39.2, 0.0, None),  # 20
    (-39.2, 1.4, (1.6201, 36.43)),
    (17.51, 1.5, None),
    (18.14, 7.1, (1.4388, 94.95)),
    (125.49, 26.759, None),
]

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 19,
    11: 21,
    12: 23,
}  # number: front surface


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
