"""Camera lens looking through a projection lens, 26 elements, 0.3765 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.019  # no value depends on it
DISTANCE = 69.71143  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-3.52979, 0.49711, 1.53158),  # 1
    (-9.78258, 1.12717, None),
    (7.41222, 0.2659, 1.83481),
    (3.841, 0.96784, None),
    (6.79133, 0.20231, 1.91082),  # 5
    (2.85544, 1.6968, None),
    (-10.31944, 0.15607, 1.72916),
    (5.18368, 3.53413, None),
    (19.11469, 0.83469, 1.8061),
    (-8.8645, 0.44996, None),  # 10
    (8.55012, 0.31445, 1.84666),
    (13.42367, 3.08867, None),
    (0.0, 3.12141, None),
    (8.11512, 1.16301, 1.497),
    (-8.11512, 0.16994, None),  # 15
    (16.79265, 1.58729, 1.6779),
    (-3.30395, 0.00116, 1.56002),
    (-3.30395, 0.15607, 1.80518),
    (3.30395, 0.00116, 1.56002),
    (3.30395, 1.67747, 1.497),  # 20
    (-8.14008, 0.50752, None),
    (-4.83016, 0.63584, 1.51007),
    (-3.61335, 2.97574, None),
    (15.47172, 0.89712, 1.84666),
    (-23.48872, 12.7365, None),  # 25
    (0.0, 7.58964, None),
    (29.83935, 0.81041, 1.497),
    (-13.72357, 0.03584, None),
    (8.58415, 0.80925, 1.497),
    (-99.09564, 0.04624, None),  # 30
    (4.23574, 0.86706, 1.6779),
    (12.44224, 0.04624, None),
    (2.85565, 1.05897, 1.497),
    (-42.48582, 0.00116, 1.56002),
    (-42.48582, 0.50405, 1.64769),  # 35
    (1.41846, 0.82551, None),
    (-17.98637, 0.24509, 1.72825),
    (1.37758, 0.00116, 1.56002),
    (1.37758, 0.82081, 1.83481),
    (16.43835, 0.23122, None),  # 40
    (0.0, 1.16764, None),
    (3.62022, 0.12139, 1.804),
    (1.36556, 0.00116, 1.56002),
    (1.36556, 0.64856, 1.80518),
    (-6.93918, 1.41945, None),  # 45
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
