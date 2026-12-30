"""Endoscope objective, 5 elements, 0.959 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it
DISTANCE = 5.207  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.204, 1.768),  # 1
    (0.771, 0.4, None),
    (1.658, 0.468, 1.923),
    (6.385, 0.297, None),
    (-2.144, 0.204, 1.883),  # 5
    (-2.181, 0.099, None),
    (0.0, 0.031, None),
    (0.0, 0.412, 1.772),
    (-1.058, 0.051, None),
    (0.0, 0.408, 1.523),  # 10
    (0.0, 0.031, None),
    (0.0, 0.612, 1.523),
    (0.0, 0.424, None),
    (4.279, 0.877, 1.523),
    (0.0, 0.02, 1.51),  # 15
    (0.0, 0.408, 1.611),  # 16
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
