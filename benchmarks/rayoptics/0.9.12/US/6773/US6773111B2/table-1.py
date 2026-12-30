"""Projection lens with two prisms, scaled to a focal length of 1, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.8723, 0.5963, 1.804),  # 1
    (9.6811, 0.0394, None),
    (2.3002, 0.1758, 1.72916),
    (1.55, 0.3041, None),
    (2.5032, 0.1311, 1.713),  # 5
    (1.3432, 0.5984, None),
    (-4.131, 0.1102, 1.84666),
    (2.2292, 1.1657, None),
    (-68.8553, 0.4177, 1.51823),
    (-2.0708, 1.7894, None),  # 10
    (4.9811, 0.1013, 1.816),
    (1.3893, 0.2419, 1.84666),
    (-11.8725, 0.1268, None),
    (0.0, 0.1506, None),
    (-2.6658, 0.3546, 1.84666),  # 15
    (-0.8822, 0.1013, 1.74),
    (3.4543, 0.0266, None),
    (5.9538, 0.4559, 1.51633),
    (-0.8721, 0.1013, 1.84666),
    (-1.5168, 0.1162, None),  # 20
    (0.0, 2.0137, 1.51633),
    (0.0, 0.1162, None),
    (27.4024, 0.4334, 1.603),
    (-2.2591, 0.0156, None),
    (3.4275, 0.5825, 1.497),  # 25
    (-1.9512, 0.1102, 1.84666),
    (-10.7451, 0.2546, None),
    (0.0, 0.1624, 1.51633),
    (0.0, 0.1, None),
    (0.0, 1.9362, 1.497),  # 30
    (0.0, 0.15, None),
    (0.0, 0.07, 1.51633),
    (0.0, 0.0, None),  # 33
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
