"""US10859808B2/objective-2: microscope objective, 16 elements, 1.801 mm, NA 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 5.403

ROWS = [  # radius (0 is flat), thickness, index
    (6.3096, 2.0535, 1.7434),  # 1
    (27.4049, 2.7905, None),
    (27.4646, 1.0, 1.64132),
    (2.3655, 1.85, None),
    (-2.3215, 3.345, 1.75844),  # 5
    (11.9358, 3.6315, 1.57098),
    (-5.6427, 0.3011, None),
    (-96.9574, 0.7538, 1.64132),
    (16.2616, 3.3501, 1.57098),
    (-10.5679, 0.7908, None),  # 10
    (27.4437, 0.7498, 1.64132),
    (6.6855, 5.4967, 1.43986),
    (-10.0791, 0.7498, 1.75844),
    (-428.0, 0.15, None),
    (9.8247, 4.2998, 1.43986),  # 15
    (-47.9219, 0.7748, 1.64132),
    (7.6295, 7.5482, 1.43986),
    (-12.5378, 0.15, None),
    (14.0837, 2.0, 1.57098),
    (43.0779, 0.15, None),  # 20
    (7.384, 3.0999, 1.57098),
    (21.5029, 0.2246, None),
    (2.8484, 3.1179, 1.75844),
    (3.3979, 0.73, 1.52033),
    (0.0, 0.15, 1.51793),  # 25
    (0.0, 0.17, 1.52626),
    (0.0, 0.0, None),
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
