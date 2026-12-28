"""US11454796B2/objective-3: microscope objective, 17 elements, 1.8 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 5.22

ROWS = [  # radius (0 is flat), thickness, index
    (5.7341, 4.9799, 1.74341),  # 1
    (10.9833, 1.0, 1.52033),
    (7.4246, 0.7302, None),
    (-13.6497, 1.0, 1.75844),
    (2.4944, 2.7941, None),  # 5
    (-2.601, 1.0, 1.64132),
    (13.2165, 3.5175, 1.57098),
    (-4.1767, 0.1, None),
    (-47.3582, 1.0, 1.75844),
    (8.8154, 3.6897, 1.43985),  # 10
    (-10.137, 0.2359, None),
    (14.5961, 1.0, 1.75844),
    (6.9303, 5.0115, 1.43985),
    (-11.5724, 1.2, 1.75844),
    (-17.712, 0.15, None),  # 15
    (9.6138, 5.5119, 1.43985),
    (-16.5762, 1.2, 1.64132),
    (7.7365, 6.6982, 1.43985),
    (-12.8125, 0.15, None),
    (310.6126, 1.8217, 1.49846),  # 20
    (-35.1301, 0.15, None),
    (12.8238, 2.4204, 1.57098),
    (-41.8387, 0.15, None),
    (2.8037, 3.4427, 1.80811),
    (2.4477, 0.3499, 1.52033),  # 25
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
