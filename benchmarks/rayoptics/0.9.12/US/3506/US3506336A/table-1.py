"""US3506336A/table-1: camera lens, 8 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (450, 7.0, (1.58913, 61.2)),  # 1
    (80.137, 47.0, None),
    (-2300, 10.0, (1.762, 40.3)),
    (-292.234, 2.0, None),
    (95.7, 18.0, (1.77252, 49.6)),  # 5
    (-707.468, 1.0, None),
    (80, 8.0, (1.53172, 48.9)),
    (84.488, 11.43, None),
    (0.0, 6.57, None),  # 9: stop
    (-91.5, 6.5, (1.74077, 27.7)),  # 10
    (98.025, 8.0, None),
    (1000, 4.0, (1.834, 37.2)),
    (71, 19.0, (1.77252, 49.6)),
    (-89.354, 0.5, None),
    (-600, 10.0, (1.77252, 49.6)),  # 15
    (-110.648, 103.9618, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
