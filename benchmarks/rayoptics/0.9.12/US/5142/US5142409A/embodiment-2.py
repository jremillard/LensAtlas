"""Ultraviolet microscope objective, 20x, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 250.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-0.846, 0.225, 1.50745),  # 1
    (18.791, 0.277, 1.4673),
    (-1.192, 0.462, None),
    (1.656, 0.324, 1.4673),
    (-8.381, 1.641, None),  # 5
    (1.634, 0.341, 1.41892),
    (-0.792, 0.093, 1.50745),
    (0.499, 0.231, 1.4673),
    (-4.795, 0.009, None),
    (0.985, 0.195, 1.4673),  # 10
    (-0.742, 0.114, 1.50745),
    (1.58, 0.019, None),
    (0.327, 0.423, 1.41892),
    (-1.532, 0.121, 1.50745),
    (0.281, 0.052, None),  # 15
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
