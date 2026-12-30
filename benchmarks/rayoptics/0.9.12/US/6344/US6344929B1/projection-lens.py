"""Projection lens for three liquid crystal panels with a long space behind it, 48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3741.2176  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (181.319, 7.6, 1.65844),  # 1
    (-328.961, 0.4, None),
    (142.765, 3.1, 1.51633),
    (39.464, 15.06, None),
    (-59.196, 2.5, 1.51633),  # 5
    (59.195, 9.41, None),
    (88.26, 4.2, 1.7725),
    (309.936, 16.6, None),
    (127.654, 5.45, 1.834),
    (-267.434, 12.0, None),  # 10
    (148.475, 8.7, 1.7725),
    (-43.472, 2.0, 1.84666),
    (-131.053, 19.93, None),
    (-54.398, 2.0, 1.48749),
    (54.398, 3.2, 1.80518),  # 15
    (65.494, 12.06, None),
    (-284.615, 13.95, 1.6968),
    (-28.685, 2.6, 1.80518),
    (-60.708, 0.25, None),
    (-1068.057, 4.6, 1.65844),  # 20
    (-138.408, 3.05, None),
    (106.584, 8.65, 1.65844),
    (-264.695, 5.0, None),
    (0.0, 45.0, 1.51633),
    (0.0, 15.193, None),  # 25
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
out["bf"] = focus(lens)
print(json.dumps(out))
