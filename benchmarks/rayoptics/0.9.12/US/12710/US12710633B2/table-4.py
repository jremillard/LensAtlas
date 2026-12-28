"""US12710633B2/table-4: microscope objective, 13 elements, 20 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 32

ROWS = [  # radius (0 is flat), thickness, index
    (26.238, 5.52, 1.8503),  # 1
    (84.972, 1.76, None),
    (34.136, 3.95, 1.4875),
    (-198.283, 1.9, 1.673),
    (15.554, 8.88, None),  # 5
    (-18.717, 3.3, 1.6127),
    (613.951, 5.0, 1.5932),
    (-33.912, 0.8, None),
    (-35.211, 1.9, 1.553),
    (30.538, 9.67, 1.4343),  # 10
    (-27.884, 0.5, None),
    (44.014, 8.0, 1.4978),
    (-77.838, 0.5, None),
    (24.935, 10.04, 1.4343),
    (-505.411, 3.13, 1.553),  # 15
    (13.531, 6.93, 1.456),
    (437.617, 0.2, None),
    (12.62, 9.45, 1.5932),
    (50.864, 0.2, None),
    (21.308, 6.84, 1.7283),  # 20
    (9.267, 1.22, None),
    (0.0, 0.17, 1.52),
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
out["fg1"] = float(build(ROWS[8:21]).fl_obj)
out["fg2"] = float(build(ROWS[0:8]).fl_obj)
print(json.dumps(out))
