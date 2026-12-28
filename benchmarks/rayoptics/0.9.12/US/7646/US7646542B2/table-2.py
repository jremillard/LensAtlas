"""US7646542B2/table-2: microscope objective, 14 elements, 17.95 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 28.72

ROWS = [  # radius (0 is flat), thickness, index
    (29.6884, 5.4523, 1.673),  # 1
    (486.9661, 3.3962, 1.51633),
    (57.7601, 0.5248, None),
    (14.3451, 6.5584, 1.43875),
    (28.9605, 2.503, 1.788),  # 5
    (10.7118, 9.4155, None),
    (-15.1661, 2.1, 1.6134),
    (35.2899, 6.3026, 1.43875),
    (-16.67, 0.1279, None),
    (22.5419, 7.7124, 1.43875),  # 10
    (-15.83, 2.4, 1.7725),
    (154.047, 0.4724, None),
    (26.1937, 4.016, 1.497),
    (-177.3687, 1.2807, None),
    (-58.226, 2.5, 1.7725),  # 15
    (23.4122, 8.5103, 1.497),
    (-22.8619, 0.6147, None),
    (22.1261, 5.3088, 1.497),
    (-123.3491, 0.1634, None),
    (11.3001, 6.314, 1.603),  # 20
    (10.1532, 0.435, None),
    (8.4983, 7.435, 1.788),
    (6.2893, 1.48382, None),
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
