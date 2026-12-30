"""Endoscope objective, 4 elements, 1.19 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.059  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.883),  # 1
    (0.953, 0.11, None),
    (0.0, 0.05, None),
    (-4.46, 0.51, 1.72916),
    (-0.503, 0.11, None),  # 5
    (3.226, 0.3, 1.80518),
    (0.752, 0.7, 1.58913),
    (2.017, 0.28, None),
    (0.0, 0.6, 1.53),
    (0.0, 0.4, 1.54),  # 10
    (0.0, 0.0, None),  # 11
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
# From surface 8, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[7:-1])
print(json.dumps(out))
