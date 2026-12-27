"""US11714261B2/table-1: camera lens, 6 elements, 1.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.42 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.19879, 0.72, (1.883, 40.87)),  # 1
    (3.021962, 2.400482, None),
    (0.0, 1.063756, (1.487, 70.24)),
    (2.08379, 0.7011686, None),
    (5.148399, 1.496958, (1.946, 17.94)),  # 5
    (-13.96172, 0.4251655, None),
    (0.0, 0.8392904, None),  # 7: stop
    (-26.02052, 0.4025145, (1.946, 17.94)),
    (2.879253, 1.5, (1.729, 54.67)),
    (-3.540116, 0.1000098, None),  # 10
    (5.193744, 1.339823, (1.804, 46.59)),
    (-21.5777, 0.3, None),
    (0.0, 0.71, (1.517, 64.17)),
    (0.0, 2.30227, None),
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
# From surface 12, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[11:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
