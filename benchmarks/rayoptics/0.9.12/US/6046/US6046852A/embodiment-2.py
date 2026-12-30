"""Camera lens, 11 elements, 470 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (252.985, 12.855, 1.4952),  # 1
    (-412.809, 0.402, None),
    (145.653, 14.863, 1.4952),
    (-2674.154, 2.41, None),
    (-903.13, 5.463, 1.651),  # 5
    (216.707, 134.974, None),
    (-145.734, 2.812, 1.65446),
    (-424.067, 1.607, None),
    (160.143, 4.178, 1.6968),
    (1028.521, 3.214, None),  # 10
    (-874.378, 4.82, 1.67339),
    (-88.133, 2.491, 1.58913),
    (0.0, 2.812, None),
    (-1716.385, 2.41, 1.781),
    (84.092, 1.5, None),  # 15
    (56.872, 5.0, 1.4914),
    (71.858, 3.5, None),
    (93.14, 2.0, 1.4914),
    (70.119, 11.085, None),
    (-856.898, 4.017, 1.618),  # 20
    (-101.065, 19.282, None),
    (0.0, 44.212, None),
    (0.0, 1.446, 1.5168),
    (0.0, 101.0599, None),  # 24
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
