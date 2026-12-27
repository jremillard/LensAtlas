"""US12687695B2/embodiment-3: camera lens, 12 elements, 36.499 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 36.499 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.233, 9.611, (1.804, 46.57)),  # 1: stop
    (-343.229, 1.529, None),
    (-764.255, 1.1, (1.5891, 61.25)),
    (18.265, 5.709, None),
    (-19.598, 1.171, (1.7847, 25.72)),  # 5
    (99.873, 2.292, None),
    (2562.896, 4.898, (1.881, 40.16)),
    (-20.358, 3.177, None),
    (-19.288, 1.1, (1.6034, 38.01)),
    (34.872, 0.0, None),  # 10
    (34.872, 6.869, (1.4565, 90.27)),
    (-42.397, 0.4, None),
    (60.639, 6.328, (1.9229, 20.88)),
    (-47.644, 1.437, None),
    (-36.362, 2.015, (1.6034, 38.01)),  # 15
    (27.145, 0.0, None),
    (27.145, 16.0, (1.554, 71.76)),
    (-36.672, 0.4, None),
    (32.12, 7.47, (1.5714, 71.62)),
    (-46.37, 0.0, None),  # 20
    (-46.37, 1.709, (1.6989, 30.05)),
    (22.101, 7.064, None),
    (27.549, 15.162, (1.5941, 60.47)),
    (-154.509, 19.606, None),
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
