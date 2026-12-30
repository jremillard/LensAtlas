"""Camera lens, 7 elements, 1 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.8135, 0.0887, 1.8061),  # 1
    (2.8782, 0.0023, None),
    (0.4419, 0.1071, 1.8061),
    (0.6246, 0.0339, None),
    (0.6965, 0.0268, 1.78472),  # 5
    (0.2948, 0.3262, None),
    (-0.346, 0.0268, 1.78472),
    (2.6761, 0.1178, 1.8061),
    (-0.6001, 0.0018, None),
    (-1.642, 0.1184, 1.7859),  # 10
    (-0.563, 0.0023, None),
    (1.7856, 0.0513, 1.79952),
    (-5.3612, 0.691682, None),  # 13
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
