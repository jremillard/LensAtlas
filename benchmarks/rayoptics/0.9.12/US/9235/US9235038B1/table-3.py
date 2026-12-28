"""US9235038B1/table-3: microscope tube lens with telescope, 7 elements, 359.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 17.992

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 153.85, None),  # 1
    (34.95, 6.9, 1.434),
    (-217.78, 4.09, 1.654),
    (217.78, 48.97, None),
    (-23.36, 2.96, 1.589),  # 5
    (254.45, 5.7, 1.805),
    (-131.01, 10.04, None),
    (188.19, 14.7, 1.434),
    (-188.19, 8.24, None),
    (148.45, 16.0, 1.434),  # 10
    (-148.45, 6.6, 1.638),
    (903.6, 153.63, None),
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
