"""US6747804B2/numerical-example-1: microscope objective, 17 elements, 1.8 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.22

ROWS = [  # radius (0 is flat), thickness, index
    (6.8626, 3.1866, 1.72047),  # 1
    (9.1177, 4.301, 1.617),
    (3.1653, 5.6898, None),
    (-2.1276, 3.3711, 1.755),
    (134.2263, 4.2874, 1.43875),  # 5
    (-5.2275, 0.365, None),
    (-19.48, 0.9404, 1.49831),
    (11.5986, 5.407, 1.43875),
    (-9.3938, 0.2, None),
    (103.4152, 0.8, 1.755),  # 10
    (15.808, 5.8479, 1.43875),
    (-8.6458, 0.7954, 1.755),
    (-25.0008, 0.2, None),
    (41.8986, 3.0743, 1.43875),
    (-20.1093, 0.2, None),  # 15
    (10.0117, 5.6428, 1.43875),
    (61.2342, 1.2964, 1.741),
    (6.833, 5.8975, 1.43875),
    (-24.2059, 0.1205, None),
    (6.7079, 2.0521, 1.497),  # 20
    (11.5121, 0.1321, None),
    (8.396, 1.6727, 1.497),
    (11.0234, 0.2767, None),
    (2.3778, 2.7702, 1.755),
    (1.9022, 0.5136, 1.51633),  # 25
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),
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
out["fg1"] = float(build(ROWS[6:25]).fl_obj)
out["fg2"] = float(build(ROWS[3:6]).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
