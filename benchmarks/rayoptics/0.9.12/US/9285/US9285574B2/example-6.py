"""Projection zoom lens at its telephoto end, 19 elements, 1.522 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.076  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.266, 0.395, 1.5168),  # 1
    (-68.988, 0.009, None),
    (4.409, 0.161, 1.65844),
    (1.955, 0.457, None),
    (12.704, 0.13, 1.497),  # 5
    (2.499, 0.567, None),
    (-2.813, 0.116, 1.8061),
    (11.406, 0.581, None),
    (-3.62, 0.182, 1.64769),
    (-2.228, 1.493, None),  # 10
    (18.145, 0.121, 1.7552),
    (3.246, 0.065, None),
    (3.365, 0.357, 1.65844),
    (-6.462, 1.064, None),
    (4.846, 0.211, 1.8061),  # 15
    (-10.392, 1.197, None),
    (-6.155, 0.081, 1.437),
    (1.98, 0.284, None),
    (-2.276, 0.105, 1.497),
    (-6.594, 0.815, None),  # 20
    (5.184, 0.19, 1.51823),
    (-3.809, 0.114, None),
    (0.0, 0.369, None),
    (-24.988, 0.156, 1.437),
    (-2.374, 0.133, None),  # 25
    (-1.722, 0.08, 1.7725),
    (-140179.337, 0.369, None),
    (7.142, 0.281, 1.437),
    (-2.307, 0.006, None),
    (28.423, 0.185, 1.497),  # 30
    (-3.245, 0.023, None),
    (25.97, 0.097, 1.8061),
    (1.929, 0.086, None),
    (2.172, 0.233, 1.497),
    (50.581, 1.919, None),  # 35
    (7.555, 0.111, 1.497),
    (0.0, 0.028, None),
    (2.963, 0.198, 1.497),
    (0.0, 0.511, None),
    (0.0, 3.307, 1.5168),  # 40
    (0.0, 0.142, None),
    (0.0, 0.085, 1.48749),
    (0.0, 0.013, None),  # 43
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
