"""US12687695B2/embodiment-5: camera lens, 12 elements, 36.493 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 36.493 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.836, 4.214, (1.804, 46.57)),  # 1: stop
    (-1106.053, 3.407, None),
    (-206.835, 2.956, (1.5891, 61.25)),
    (21.269, 6.412, None),
    (-20.976, 1.612, (1.7847, 25.72)),  # 5
    (231.79, 2.075, None),
    (3160.842, 5.322, (1.881, 40.16)),
    (-24.257, 5.218, None),
    (-23.186, 1.624, (1.6034, 38.01)),
    (54.244, 0.0, None),  # 10
    (54.244, 9.206, (1.4565, 90.27)),
    (-35.073, 0.4, None),
    (72.437, 7.058, (1.9229, 20.88)),
    (-71.17, 2.366, None),
    (-50.389, 4.5, (1.6034, 38.01)),  # 15
    (32.574, 0.0, None),
    (32.574, 13.09, (1.554, 71.76)),
    (-46.293, 1.501, None),
    (35.245, 8.803, (1.5714, 71.62)),
    (-57.172, 0.0, None),  # 20
    (-57.172, 1.1, (1.6989, 30.05)),
    (25.803, 5.263, None),
    (30.838, 5.861, (1.5941, 60.47)),
    (-425.564, 29.772, None),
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
