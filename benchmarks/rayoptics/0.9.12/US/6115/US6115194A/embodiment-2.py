"""Projection lens for liquid crystal panels, 35 mm, F/1.4, version 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 815.8  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (58.0893, 9.1, 1.808101),  # 1
    (-359.8826, 7.8, None),
    (-101.6593, 3.0, 1.489151),
    (20.0845, 5.10009, None),
    (520.5482, 3.0, 1.489151),  # 5
    (23.3358, 6.0, 1.808101),
    (615.5503, 2.94, None),
    (0.0, 8.51, None),
    (-22.7254, 5.0, 1.855065),
    (98.5966, 11.1, 1.71615),  # 10
    (-27.8018, 0.3, None),
    (212.8412, 7.18, 1.808101),
    (-72.0148, 0.3, None),
    (44.6976, 7.04, 1.808101),
    (179.5327, 11.09, None),  # 15
    (0.0, 32.0, 1.624089),
    (0.0, 0.0, None),
    (0.0, 0.7, 1.460076),
    (0.0, 0.0, None),  # 19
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
