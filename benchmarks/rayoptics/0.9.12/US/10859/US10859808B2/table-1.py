"""US10859808B2/table-1: microscope objective, 16 elements, 1.8009 mm, NA 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 5.4027

ROWS = [  # radius (0 is flat), thickness, index
    (6.7507, 2.15, 1.7434),  # 1
    (73.7044, 2.7515, None),
    (-24.0146, 1.0, 1.64132),
    (2.6281, 1.85, None),
    (-2.5913, 3.41, 1.75844),  # 5
    (13.6914, 3.52, 1.57098),
    (-5.5353, 0.3744, None),
    (-83.4717, 0.75, 1.64132),
    (30.8626, 2.73, 1.43986),
    (-10.0255, 0.8904, None),  # 10
    (20.0544, 0.75, 1.64132),
    (6.6481, 5.51, 1.43986),
    (-8.4747, 0.75, 1.75844),
    (-78.1, 0.2099, None),
    (10.205, 4.72, 1.43986),  # 15
    (-20.7526, 0.95, 1.64132),
    (8.2672, 6.68, 1.43986),
    (-13.7087, 0.15, None),
    (27.2881, 2.21, 1.57098),
    (-48.4017, 0.2203, None),  # 20
    (8.3325, 3.39, 1.57098),
    (36.6893, 0.12, None),
    (2.9038, 3.26, 1.75844),
    (2.9072, 0.75, 1.52033),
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
