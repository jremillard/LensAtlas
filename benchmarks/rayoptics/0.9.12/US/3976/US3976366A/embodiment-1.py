"""Wide-angle lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (190.75, 24.59, 1.6779),  # 1
    (338.6, 0.55, None),
    (116.61, 8.2, 1.7859),
    (58.66, 35.08, None),
    (109.84, 8.2, 1.7859),  # 5
    (58.41, 10.93, None),
    (107.9, 5.46, 1.7859),
    (61.18, 10.93, None),
    (203.49, 20.55, 1.59551),
    (-390.66, 0.82, None),  # 10
    (204.5, 5.46, 1.6968),
    (48.75, 39.12, 1.5927),
    (-73.14, 8.74, None),
    (-131.43, 39.34, 1.8074),
    (-70.21, 5.46, 1.84666),  # 15
    (326.17, 4.37, None),
    (-364.77, 14.59, 1.618),
    (-78.24, 0.82, None),
    (-485.85, 15.57, 1.618),
    (-116.31, 203.282878, None),  # 20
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
