"""Camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.91258, 0.061001, 1.66787),  # 1
    (0.67632, 0.325923, None),
    (-1.72515, 0.354358, 1.5781),
    (-1.35142, 0.176911, None),
    (0.96714, 0.088581, 1.744),  # 5
    (0.59037, 0.237079, None),
    (0.878, 0.109338, 1.74367),
    (3.11418, 0.131277, None),
    (1.09391, 0.126153, 1.68135),
    (-1.36081, 0.093002, None),  # 10
    (-0.93251, 0.157181, 1.48842),
    (0.86196, 0.055386, None),
    (-5.5414, 0.036662, 1.80031),
    (0.6614, 0.133165, 1.51009),
    (-0.73466, 0.002002, None),  # 15
    (-11.12371, 0.066729, 1.7147),
    (-1.5751, 1.3547, None),  # 17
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
