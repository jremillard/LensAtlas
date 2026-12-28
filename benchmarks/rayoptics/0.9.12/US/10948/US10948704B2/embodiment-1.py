"""US10948704B2/embodiment-1: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (14.0427, 3.57, 1.49846),  # 1
    (-185.9612, 0.301, None),
    (18.1858, 3.897, 1.43986),
    (-20.4365, 1.561, 1.48915),
    (20.1257, 0.471, None),  # 5
    (8.5226, 2.977, 1.43986),
    (-36.266, 2.523, 1.75844),
    (5.7177, 2.746, None),
    (-7.3477, 1.733, 1.51825),
    (10.1728, 3.09, 1.43986),  # 10
    (-9.8755, 8.021, None),
    (22.1977, 3.268, 1.51825),
    (-20.4097, 13.244, None),
    (0.0, 0.17, 1.52626),
    (0.0, 0.00891, None),  # 15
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
out["fg1"] = float(build(ROWS[8:13]).fl_obj)
out["fg2"] = float(build(ROWS[0:8]).fl_obj)
print(json.dumps(out))
