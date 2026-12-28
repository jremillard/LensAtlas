"""US3822931A/lens-1: microscope objective, 8 elements, 2.09 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.762

ROWS = [  # radius (0 is flat), thickness, index
    (-3.802, 5.05, 1.486),  # 1
    (-8.619, 7.96, None),
    (19.9, 1.65, 1.434),
    (-19.9, 0.12, None),
    (6.56, 2.35, 1.434),  # 5
    (-9.253, 0.64, 1.834),
    (10.054, 1.93, 1.434),
    (-14.054, 0.12, None),
    (5.67, 1.6, 1.434),
    (24.87, 0.1, None),  # 10
    (2.978, 1.28, 1.486),
    (4.661, 0.07, None),
    (1.608, 1.89, 1.516),
    (1.262, 0.492, None),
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
