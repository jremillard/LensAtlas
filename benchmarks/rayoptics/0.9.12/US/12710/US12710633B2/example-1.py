"""US12710633B2/example-1: microscope objective, 13 elements, 20 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 30

ROWS = [  # radius (0 is flat), thickness, index
    (25.735, 5.51, 1.8503),  # 1
    (81.976, 1.19, None),
    (32.52, 4.74, 1.4875),
    (-180.493, 1.6, 1.673),
    (14.702, 8.7, None),  # 5
    (-17.005, 2.49, 1.6127),
    (-140.892, 5.68, 1.5932),
    (-32.223, 0.8, None),
    (-35.321, 1.87, 1.553),
    (33.618, 9.2, 1.4343),  # 10
    (-25.941, 0.5, None),
    (44.093, 8.0, 1.4978),
    (-68.673, 0.5, None),
    (26.16, 8.47, 1.4343),
    (-86.281, 2.38, 1.553),  # 15
    (14.527, 7.73, 1.456),
    (621.234, 0.2, None),
    (14.062, 9.72, 1.5932),
    (72.385, 0.2, None),
    (20.308, 7.36, 1.7283),  # 20
    (9.455, 1.7, None),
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
