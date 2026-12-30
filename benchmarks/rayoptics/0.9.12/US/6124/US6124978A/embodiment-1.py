"""Projection lens for liquid crystal panels, 35.2 mm, F/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 733.3  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (29.1576, 7.82, 1.839292),  # 1
    (79.1988, 0.3, None),
    (26.8913, 6.0, 1.534302),
    (13.2102, 10.03, None),
    (0.0, 6.46, None),  # 5
    (-14.9408, 4.13, 1.855042),
    (82.959, 9.0, 1.776206),
    (-23.7507, 0.3, None),
    (0.0, 7.27, 1.839615),
    (-38.0249, 0.3, None),  # 10
    (43.701, 4.81, 1.839615),
    (169.0343, 7.0, None),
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
