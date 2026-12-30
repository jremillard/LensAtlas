"""Projection lens for liquid crystal panels, 35 mm, F/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 798.8  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (78.0824, 7.7, 1.704445),  # 1
    (-346.2385, 0.3, None),
    (37.5533, 6.42, 1.855065),
    (86.9737, 4.92, None),
    (-629.5946, 3.0, 1.855065),  # 5
    (18.5532, 7.51, None),
    (-49.8672, 4.0, 1.489151),
    (74.8754, 6.0, 1.808101),
    (-49.4312, -4.36, None),
    (0.0, 16.36, None),  # 10
    (-28.456, 3.0, 1.855065),
    (228.928, 12.04, 1.776205),
    (-27.7681, 0.3, None),
    (125.2737, 5.44, 1.808101),
    (-153.7593, 0.3, None),  # 15
    (46.4771, 5.72, 1.808101),
    (150.9219, 11.26, None),
    (0.0, 32.0, 1.624089),
    (0.0, 0.0, None),
    (0.0, 0.7, 1.460076),  # 20
    (0.0, 0.0, None),  # 21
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
out["ratio_1"] = None  # this program cannot calculate it
out["ratio_2"] = None  # this program cannot calculate it
print(json.dumps(out))
