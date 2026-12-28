"""US12656589B2/example-3: microscope objective, 18 elements, 100 mm, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius (0 is flat), thickness, index
    (22.197, 3.188, 1.762),  # 1
    (14867.0, 0.1, None),
    (17.827, 3.682, 1.434),
    (-91.448, 0.8, 1.738),
    (8.016, 4.852, 1.434),  # 5
    (125.539, 0.1, None),
    (8.784, 3.279, 1.498),
    (25.301, 1.488, 1.738),
    (9.461, 3.626, None),
    (-16.759, 2.21, 1.738),  # 10
    (-11.32, 0.1, None),
    (3.982, 3.848, 1.498),
    (2.077, 2.986, None),
    (-2.404, 2.878, 1.883),
    (-3.751, 0.1, None),  # 15
    (94.513, 1.371, 1.498),
    (-7.302, 0.1, None),
    (8.6, 1.49, 1.498),
    (-23.958, 0.1, None),
    (4.451, 1.564, 1.569),  # 20
    (14.658, 0.1, None),
    (2.621, 1.486, 1.883),
    (2.801, 2.299, None),
    (-1.942, 1.73, 1.883),
    (-2.793, 0.1, None),  # 25
    (85.753, 2.321, 1.498),
    (-8.391, 9.171, None),
    (-51.391, 1.773, 1.861),
    (-19.374, 0.1, None),
    (24.265, 3.053, 1.861),  # 30
    (-26.964, 1.284, None),
    (-16.5, 1.0, 1.755),
    (0.0, 3.391, None),
    (0.0, -0.3078, None),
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
out["fg1"] = float(build(ROWS[15:32]).fl_obj)
out["fg2"] = float(build(ROWS[0:15]).fl_obj)
print(json.dumps(out))
