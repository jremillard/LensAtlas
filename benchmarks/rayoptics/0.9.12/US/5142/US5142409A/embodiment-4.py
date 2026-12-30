"""Ultraviolet microscope objective, 10x, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 250.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-0.706, 0.105, 1.50745),  # 1
    (-0.962, 0.011, None),
    (1.963, 0.21, 1.4673),
    (-1.696, 1.088, None),
    (-48.894, 0.07, 1.50745),  # 5
    (0.493, 0.21, 1.4673),
    (-2.84, 0.035, None),
    (6.42, 0.07, 1.50745),
    (0.451, 0.249, 1.4673),
    (-0.468, 0.07, 1.50745),  # 10
    (3.479, 0.007, None),
    (0.603, 0.488, 1.4673),
    (-8.339, 0.007, None),
    (0.511, 0.477, 1.50745),
    (0.235, 0.049, None),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
