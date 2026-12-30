"""Fisheye lens, 11 elements, 1 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.78, 1.96, 1.84988),  # 1
    (6.88, 3.25, None),
    (12.003, 0.91, 1.84982),
    (5.161, 3.61, None),
    (-27.302, 1.03, 1.85054),  # 5
    (5.513, 3.27, 1.8488),
    (-18.439, 0.12, None),
    (13.757, 0.9, 1.78793),
    (4.888, 6.45, None),
    (9.131, 2.39, 1.49999),  # 10
    (-8.328, 0.22, None),
    (-13.778, 0.63, 1.84995),
    (5.69, 0.96, None),
    (8.213, 1.79, 1.59991),
    (-10.048, 1.84, None),  # 15
    (0.0, 2.62, None),
    (21.168, 0.66, 1.84994),
    (5.51, 2.78, 1.57613),
    (-11.98, 0.1, None),
    (6.968, 1.61, 1.73001),  # 20
    (-82.089, 2.72, None),
    (0.0, 3.5, 1.5168),
    (0.0, 1.105363, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[20:-1])
print(json.dumps(out))
