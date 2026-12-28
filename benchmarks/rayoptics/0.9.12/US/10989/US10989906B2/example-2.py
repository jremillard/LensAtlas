"""US10989906B2/example-2: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.4902

ROWS = [  # radius (0 is flat), thickness, index
    (35.0232, 5.5, 1.497),  # 1
    (-64.8748, 4.5, None),
    (-50.5176, 2.0, 1.801),
    (0.0, 41.989, None),
    (62.6438, 3.0, 1.80518),  # 5
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),
    (40.795, 38.5908, None),
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),  # 10
    (121.5478, 5.0, 1.497),
    (-35.0232, 22.95706, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
