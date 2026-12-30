"""Camera lens, 7 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7.929, 0.28, 1.7725),  # 1
    (2.467, 0.57, None),
    (4.528, 0.82, 1.80517),
    (-10.587, 0.04, None),
    (2.793, 0.19, 1.7725),  # 5
    (1.023, 1.07, None),
    (0.0, 0.61, None),
    (-3.218, 1.05, 1.71299),
    (-2.322, 0.36, None),
    (0.0, 0.85, None),  # 10
    (197.034, 0.25, 1.80517),
    (1.868, 1.11, 1.71299),
    (-3.475, 0.04, None),
    (2.892, 0.73, 1.7725),
    (2807.55, 0.0, None),  # 15
    (0.0, 0.96, 1.51632),
    (0.0, 1.56, None),  # 17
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
