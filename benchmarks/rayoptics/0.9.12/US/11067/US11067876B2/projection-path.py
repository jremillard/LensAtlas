"""Projection lens sharing its front with a camera, 24 elements, 0.6751 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.034  # no value depends on it
DISTANCE = 69.71143  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-3.52979, 0.49711, 1.53158),  # 1
    (-9.78259, 1.12717, None),
    (7.41222, 0.2659, 1.83481),
    (3.84099, 0.96784, None),
    (6.79132, 0.20231, 1.91082),  # 5
    (2.85544, 1.6968, None),
    (-10.31944, 0.15607, 1.72916),
    (5.18367, 3.53413, None),
    (19.11469, 0.83469, 1.8061),
    (-8.8645, 0.44996, None),  # 10
    (8.55013, 0.31445, 1.84666),
    (13.42367, 3.08867, None),
    (0.0, 3.12141, None),
    (8.11511, 1.16301, 1.497),
    (-8.11511, 0.16994, None),  # 15
    (16.79265, 1.58729, 1.6779),
    (-3.30395, 0.00116, 1.56002),
    (-3.30395, 0.15607, 1.80518),
    (3.30395, 0.00116, 1.56002),
    (3.30395, 1.67747, 1.497),  # 20
    (-8.14007, 0.50752, None),
    (-4.83016, 0.63584, 1.51007),
    (-3.61335, 2.97574, None),
    (15.47172, 0.89712, 1.84666),
    (-23.48872, 6.87981, None),  # 25
    (0.0, 4.97113, None),
    (-43.70954, 0.21965, 1.8061),
    (6.24224, 0.00231, 1.56002),
    (6.24224, 2.05204, 1.63854),
    (-8.51897, 0.11561, None),  # 30
    (5.92761, 1.38729, 1.6968),
    (0.0, 3.23702, None),
    (3.15643, 0.11676, 1.5927),
    (2.29873, 1.33989, None),
    (0.0, 1.27746, None),  # 35
    (-2.04959, 0.11561, 1.80518),
    (8.51832, 0.00116, 1.56002),
    (8.51832, 0.74567, 1.59282),
    (-3.26747, 0.02312, None),
    (-38.82244, 1.51446, 1.497),  # 40
    (-3.18634, 0.77688, None),
    (9.35012, 0.64625, 1.92286),
    (-18.43605, 1.95319, None),
    (0.0, 4.57864, 1.51633),
    (0.0, 0.26564, None),  # 45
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
