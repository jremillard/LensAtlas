"""US12831106B2/table-3: microscope objective, 7 elements, 100 mm, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius (0 is flat), thickness, index
    (16.263, 4.953, 1.49782),  # 1
    (-158.897, 1.0, None),
    (18.469, 3.877, 1.43254),
    (-39.045, 1.503, 1.834),
    (195.29, 1.0, None),  # 5
    (-345.459, 1.701, 1.80809),
    (-31.725, 1.0, 1.83481),
    (21.999, 16.889, None),
    (-8.247, 1.0, 1.59319),
    (-28.258, 19.889, None),  # 10
    (55.854, 2.237, 1.673),
    (-37.069, 8.98, None),
    (0.0, 0.17, 1.52216),
    (0.0, 0.84611, None),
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
