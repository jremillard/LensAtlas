"""Ultraviolet microscope objective, 20x, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 250.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-0.884, 0.221, 1.50745),  # 1
    (-1.536, 0.012, None),
    (2.283, 0.291, 1.4673),
    (-1.721, 1.566, None),
    (-0.851, 0.116, 1.50745),  # 5
    (0.599, 0.384, 1.4673),
    (-1.233, 0.061, None),
    (1.905, 0.116, 1.50745),
    (0.489, 0.442, 1.4673),
    (-0.528, 0.116, 1.50745),  # 10
    (5.352, 0.012, None),
    (0.692, 0.233, 1.4673),
    (-2.107, 0.006, None),
    (0.49, 0.494, 1.4673),
    (-0.299, 0.116, 1.50745),  # 15
    (0.267, 0.058, None),  # 16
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
