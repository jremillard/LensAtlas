"""US4150871A/embodiment-3: microscope objective, 5 elements, 1 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.8358, 0.1159, 1.618),  # 1
    (-2.8955, 0.0849, None),
    (0.3832, 0.2189, 1.618),
    (0.4858, 0.0138, None),
    (0.0, 0.1325, 1.84666),  # 5
    (0.2321, 0.2661, None),
    (-5.9537, 0.1065, 1.691),
    (-1.1096, 0.0296, None),
    (0.8133, 0.0976, 1.7725),
    (-0.7385, 0.4122, None),  # 10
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
