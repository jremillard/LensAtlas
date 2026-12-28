"""US3006249A/example-1: camera lens, 8 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (87, 6.9, (1.744, 44.9)),  # 1
    (121.4, 0.6, None),
    (33.1, 10.4, (1.744, 44.9)),
    (147.9, 3.0, (1.6668, 33.09)),
    (24.2, 5.4, None),  # 5
    (49.4, 4.4, (1.72, 50.31)),
    (60.7, 7.0, None),
    (0.0, 3.0, None),  # 8: stop
    (-117.9, 4.4, (1.72, 50.31)),
    (-52.2, 3.9, None),  # 10
    (-26.2, 3.0, (1.6989, 30.05)),
    (-182.1, 10.4, (1.744, 44.9)),
    (-34.4, 6.0, None),
    (-84.3, 8.9, (1.744, 44.9)),
    (-61.9, 64.0575, None),  # 15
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
