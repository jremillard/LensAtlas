"""US11454796B2/objective-2: microscope objective, 17 elements, 1.8 mm, NA 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 5.184

ROWS = [  # radius (0 is flat), thickness, index
    (5.9548, 4.4781, 1.7434),  # 1
    (43.9483, 1.0, 1.52033),
    (4.7878, 1.1, None),
    (-15.3287, 1.0, 1.75844),
    (3.5983, 1.6837, None),  # 5
    (-2.0873, 1.0, 1.64132),
    (8.042, 5.3744, 1.57098),
    (-4.948, 0.108, None),
    (19.9374, 1.0, 1.75844),
    (7.0959, 3.6384, 1.43986),  # 10
    (-12.1123, 0.1977, None),
    (11.5391, 1.1, 1.75844),
    (5.9242, 5.3168, 1.43986),
    (-9.956, 1.2, 1.75844),
    (-55.7363, 0.15, None),  # 15
    (11.4557, 4.1771, 1.43986),
    (-15.7843, 1.3, 1.64132),
    (10.7275, 4.7064, 1.43986),
    (-10.343, 0.15, None),
    (132.2308, 2.1385, 1.43986),  # 20
    (-18.9408, 0.15, None),
    (14.2853, 2.9932, 1.57098),
    (-78.8278, 0.15, None),
    (2.656, 3.0065, 1.80811),
    (2.6086, 0.55, 1.51825),  # 25
    (0.0, 0.15, 1.51793),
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
out["fg1"] = float(build(ROWS[23:25]).fl_obj)
out["fg2"] = float(build(ROWS[8:23]).fl_obj)
out["fg3"] = float(build(ROWS[5:8]).fl_obj)
out["fg4"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
