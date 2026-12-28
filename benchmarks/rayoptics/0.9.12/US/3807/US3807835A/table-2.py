"""US3807835A/table-2: microscope eyepiece, 6 elements, 16.126 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 0.80632

ROWS = [  # radius (0 is flat), thickness, index
    (-57.67, 1.802, 1.78472),  # 1
    (39.257, 5.517, 1.6209),
    (-18.29, 0.5, None),
    (147.398, 4.941, 1.6209),
    (-44.428, 0.5, None),  # 5
    (30.87, 8.519, 1.6209),
    (69.122, 41.39, None),
    (-38.3, 2.501, 1.78472),
    (-19.075, 1.801, 1.51742),
    (214.5, -25.72, None),  # 10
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
