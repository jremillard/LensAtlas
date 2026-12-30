"""Projection lens with a long space behind it, 142 mm, F/4.6, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (92.5, 5.3, 1.48749),  # 1
    (911.9, 0.2, None),
    (72.0, 3.2, 1.58913),
    (38.54, 5.5, None),
    (150.0, 3.0, 1.58913),  # 5
    (56.04, 27.0, None),
    (0.0, 25.0, None),
    (82.5, 8.2, 1.62588),
    (-82.5, 2.3, 1.63854),
    (117.1, 50.0, None),  # 10
    (-115.0, 2.8, 1.69895),
    (189.0, 9.0, 1.48749),
    (-83.4, 0.2, None),
    (-265.0, 6.2, 1.48749),
    (-89.95, 0.2, None),  # 15
    (915.0, 6.0, 1.48749),
    (-138.3, 255.28, None),  # 17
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
