"""US4232940A/embodiment-1: microscope objective, 13 elements, 1 mm, NA 1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.74

ROWS = [  # radius (0 is flat), thickness, index
    (-3.1388, 1.0934, 1.50378),  # 1
    (3.8974, 1.4803, 1.78472),
    (-20.0448, 5.3931, None),
    (-3.6272, 0.6143, 1.6134),
    (5.0522, 2.2727, 1.43389),  # 5
    (-3.32, 0.0614, None),
    (102.7113, 0.6143, 1.6134),
    (4.4238, 2.6044, 1.43389),
    (-3.3477, 0.6143, 1.6134),
    (-8.519, 0.5344, None),  # 10
    (5.9386, 3.317, 1.43389),
    (-4.355, 0.6143, 1.74),
    (6.6972, 3.016, 1.755),
    (-7.4939, 0.0307, None),
    (3.5319, 1.5971, 1.72342),  # 15
    (7.0921, 0.0123, None),
    (1.6929, 1.7568, 1.883),
    (0.4607, 0.4484, 1.51742),
    (0.0, 0.18678, 1.515),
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
