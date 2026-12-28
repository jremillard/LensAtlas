"""US5159492A/table-1: microscope objective, 4 elements, 60 mm, NA 0.04167. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 5.0003

ROWS = [  # radius (0 is flat), thickness, index
    (8.0, 5.7, 1.454404),  # 1
    (-5.786, 0.23, None),
    (-5.286, 0.7, 1.488346),
    (14.539, 22.95, None),
    (-3.755, 1.45, 1.488346),  # 5
    (-27.3, 4.0, None),
    (563.227, 0.9, 1.488346),
    (-6.182, 9.11558, None),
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
