"""Camera lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 7.1407  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1.23155, 0.06316, 1.61117),  # 1
    (0.70388, 0.28121, None),
    (1.50662, 0.05263, 1.61117),
    (0.9238, 0.20631, None),
    (2.98847, 0.05263, 1.60729),  # 5
    (0.8191, 0.19952, None),
    (1.65922, 0.10526, 1.72342),
    (-10.16219, 0.12219, None),
    (1.08565, 0.38597, 1.60311),
    (-1.46681, 0.29961, None),  # 10
    (-0.63435, 0.03509, 1.74077),
    (2.01901, 0.04912, None),
    (-2.67331, 0.09474, 1.6935),
    (-0.59919, 0.00702, None),
    (85.43513, 0.09123, 1.6935),  # 15
    (-1.33708, 1.4422, None),  # 16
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
