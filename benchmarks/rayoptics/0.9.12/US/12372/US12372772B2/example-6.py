"""Endoscope objective, 6 elements, 0.887 mm, f/8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.044  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, 1.88299),  # 1
    (1.2089, 0.4943, None),
    (0.0, 0.35, 2.00069),
    (0.0, 0.035, None),
    (0.0, 0.3497, 1.95375),  # 5
    (1.2884, 1.5093, 1.7888),
    (-2.1035, 0.8958, None),
    (0.0, 0.0765, None),
    (-2.058, 0.4244, 1.497),
    (-1.1806, 0.1, None),  # 10
    (13.3819, 0.6375, 1.497),
    (-0.705, 0.3, 2.00069),
    (-1.1319, 0.3959, None),
    (0.0, 1.25, 1.55919),
    (0.0, 1.25, 1.55919),  # 15
    (0.0, 0.4, 1.47144),
    (0.0, 0.0111, None),  # 17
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
