"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it
DISTANCE = 1.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-8.436, 1.598, 2.0033),  # 1
    (-3.397, 1.61, None),
    (1.933, 1.161, 1.89286),
    (0.919, 1.111, None),
    (-1.796, 2.509, 1.618),  # 5
    (-2.042, 0.139, None),
    (14.931, 1.619, 1.497003),
    (-2.31, 0.946, 1.854779),
    (-5.98, 0.118, None),
    (7.354, 1.581, 1.59522),  # 10
    (-12.587, 0.12, None),
    (3.774, 2.5, 1.816),
    (0.0, 1.994, 1.333044),  # 13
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
out["f1"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
