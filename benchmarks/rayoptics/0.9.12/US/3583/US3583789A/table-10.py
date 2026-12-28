"""US3583789A/table-10: microscope objective, 6 elements, 6.917 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 8.9858

ROWS = [  # radius (0 is flat), thickness, index
    (20.48, 4.16, 1.514),  # 1
    (-10.96, 3.12, 1.749),
    (-40.56, 0.48, None),
    (20.16, 3.76, 1.514),
    (-12.24, 1.52, 1.72),  # 5
    (-69.2, 0.48, None),
    (10.72, 2.48, 1.514),
    (78.72, 0.24, None),
    (5.36, 7.2, 1.62),
    (6.32, 0.56, None),  # 10
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
print(json.dumps(out))
