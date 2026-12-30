"""Camera lens, 11 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.9883, 0.185, 1.6968),  # 1
    (9.3516, 0.0039, None),
    (1.714, 0.0818, 1.618),
    (0.5467, 0.2532, None),
    (1.8936, 0.06, 1.618),  # 5
    (0.6699, 0.14, None),
    (23.0909, 0.3051, 1.7557),
    (-5.3541, 0.005, None),
    (1.076, 0.0633, 1.785),
    (0.6336, 0.1039, None),  # 10
    (0.8961, 0.3138, 1.7003),
    (-2.8234, 0.1143, 1.5725),
    (-2.3429, 0.1552, None),
    (1.9367, 0.0722, 1.92286),
    (1.1427, 0.0569, None),  # 15
    (-7.8761, 0.1185, 1.618),
    (-0.8624, 0.0039, None),
    (-5.8494, 0.05, 1.765),
    (0.8038, 0.2535, 1.60311),
    (-1.1525, 1.75, None),  # 20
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
