"""US5978147A/example-2: microscope objective, 13 elements, 2 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.2

ROWS = [  # radius (0 is flat), thickness, index
    (13.691, 1.6, 1.57501),  # 1
    (-131.1915, 8.75, None),
    (-506.2248, 1.17, 1.51823),
    (2.4845, 1.22, None),
    (-2.6167, 7.59, 1.52682),  # 5
    (18.0, 3.95, 1.49782),
    (-8.0827, 2.0, None),
    (22.381, 4.6, 1.43385),
    (-8.7079, 0.9, 1.61266),
    (18.0032, 4.2, 1.43385),  # 10
    (-19.026, 0.2, None),
    (13.0155, 6.7, 1.43385),
    (-11.2832, 0.9, 1.52682),
    (54.2889, 0.1, None),
    (16.2893, 2.7, 1.49782),  # 15
    (-125.7841, 0.1, None),
    (8.1504, 2.8, 1.49782),
    (18.3008, 0.1, None),
    (5.0303, 2.65, 1.603),
    (6.4596, 0.1, None),  # 20
    (2.3003, 2.7, 1.51823),
    (0.0, 0.24, 1.51536),
    (0.0, 0.17, 1.52216),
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
