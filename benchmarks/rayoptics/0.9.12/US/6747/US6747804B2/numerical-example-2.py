"""US6747804B2/numerical-example-2: microscope objective, 16 elements, 1.8 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius (0 is flat), thickness, index
    (5.6059, 2.7188, 1.73777),  # 1
    (7.6346, 3.4905, 1.6779),
    (2.5781, 2.4894, None),
    (-1.9303, 2.8474, 1.741),
    (29.6373, 3.8192, 1.43875),  # 5
    (-4.1449, 0.0998, None),
    (-23.5004, 0.7607, 1.51633),
    (6.3117, 5.2361, 1.43875),
    (-8.5944, 0.1, None),
    (140.3679, 1.212, 1.755),  # 10
    (24.5755, 4.092, 1.43875),
    (-6.7987, 1.312, 1.755),
    (-20.1201, 0.0996, None),
    (27.4359, 2.6776, 1.43875),
    (-37.3858, 0.1, None),  # 15
    (10.0738, 5.0349, 1.43875),
    (-20.105, 1.024, 1.741),
    (8.2962, 4.9598, 1.43875),
    (-11.9388, 0.1, None),
    (5.7417, 3.6613, 1.43875),  # 20
    (41.4271, 0.1, None),
    (2.4571, 2.805, 1.755),
    (1.566, 0.5, 1.51633),
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),  # 25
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
