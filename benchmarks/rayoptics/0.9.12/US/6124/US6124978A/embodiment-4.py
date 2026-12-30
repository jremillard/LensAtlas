"""Projection lens for liquid crystal panels, 35.1 mm, F/1.7, version 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 774.8  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (26.6959, 8.00091, 1.839319),  # 1
    (60.1955, 0.3, None),
    (24.1386, 5.66029, 1.652217),
    (12.394, 10.0, None),
    (0.0, 6.31, None),  # 5
    (-15.0654, 3.92405, 1.761666),
    (73.557, 9.00008, 1.732333),
    (-22.9801, 0.3, None),
    (1526.3124, 10.00356, 1.776205),
    (-38.4678, 0.3, None),  # 10
    (39.1598, 5.00754, 1.808105),
    (115.746, 6.99534, None),
    (0.0, 32.0, 1.624084),
    (0.0, 0.0, None),
    (0.0, 0.7, 1.460075),  # 15
    (0.0, 0.0, None),  # 16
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
print(json.dumps(out))
