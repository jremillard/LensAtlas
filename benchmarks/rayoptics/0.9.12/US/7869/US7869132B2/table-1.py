"""US7869132B2/table-1: microscope objective, 13 elements, 7.1838 mm, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.086

ROWS = [  # radius (0 is flat), thickness, index
    (12.2826, 2.8, 1.673),  # 1
    (18.6412, 8.2967, None),
    (15.3052, 2.2, 1.6134),
    (8.0008, 5.7728, None),
    (-6.0773, 2.1621, 1.741),  # 5
    (-35.2043, 10.0246, 1.497),
    (-10.9415, 0.27, None),
    (21.88, 1.9, 1.741),
    (12.6287, 9.6635, 1.43875),
    (-13.7154, 1.9, 1.673),  # 10
    (-43.9925, 0.5919, None),
    (17.894, 9.0, 1.43875),
    (-15.1716, 1.9, 1.673),
    (-126.6562, 4.0, 1.497),
    (-24.2042, 1.1825, None),  # 15
    (13.6341, 3.6, 1.56907),
    (36.5263, 0.477, None),
    (6.8605, 5.7088, 1.7725),
    (5.9903, 1.15, 1.45852),
    (0.0, 1.7293, 1.33422),  # 20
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
