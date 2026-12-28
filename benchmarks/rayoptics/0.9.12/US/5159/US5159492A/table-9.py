"""US5159492A/table-9: microscope objective, 4 elements, 150 mm, NA 0.01667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 5.0031

ROWS = [  # radius (0 is flat), thickness, index
    (6.632, 1.95, 1.454404),  # 1
    (-5.657, 0.15, None),
    (-5.32, 6.0, 1.488346),
    (14.916, 14.27, None),
    (-1.742, 0.9, 1.488346),  # 5
    (2.97, 8.9, None),
    (54.673, 1.7, 1.454404),
    (-6.196, 11.01942, None),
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
