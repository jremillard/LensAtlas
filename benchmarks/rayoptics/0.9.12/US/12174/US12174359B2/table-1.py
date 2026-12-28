"""US12174359B2/table-1: microscope objective, 9 elements, 10 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius (0 is flat), thickness, index
    (19.67, 1.01, 1.6968),  # 1
    (8.415, 6.339, 1.7686),
    (13.143, 7.313, None),
    (-8.913, 1.787, 1.7434),
    (24.58, 5.533, 1.5945),  # 5
    (-15.645, 0.298, None),
    (39.809, 6.325, 1.4399),
    (-18.171, 0.994, None),
    (21.91, 7.462, 1.4399),
    (-15.962, 1.01, 1.694),  # 10
    (0.0, 0.429, None),
    (15.732, 11.629, 1.4399),
    (-53.084, 0.185, None),
    (9.173, 8.18, 1.8882),
    (6.492, 1.485, None),  # 15
    (0.0, 0.17, 1.5256),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
