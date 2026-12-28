"""US4027951A/example-iv: microscope objective, 8 elements, 137.4 mm, NA 0.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.24406

ROWS = [  # radius (0 is flat), thickness, index
    (20.28, 3.2, 1.50032),  # 1
    (-17.0, 0.6, 1.74),
    (-105.0, 0.1, None),
    (13.32, 2.0, 1.62374),
    (51.0, 16.5, None),  # 5
    (-4.6, 0.8, 1.713),
    (9.0, 0.5, None),
    (-9.0, 0.7, 1.713),
    (9.0, 1.5, 1.7552),
    (-21.0, 15.0, None),  # 10
    (-21.0, 2.2, 1.62041),
    (-14.2, 0.1, None),
    (320.0, 3.2, 1.6228),
    (-26.3, 2.1, None),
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
