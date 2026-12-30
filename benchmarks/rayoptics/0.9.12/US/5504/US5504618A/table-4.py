"""Ultraviolet warning lens with filter crystals, 120 degrees, f/0.628. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (68.072, 3.048, 1.4584),  # 1
    (23.4188, 24.2062, None),
    (-153.035, 26.543, 1.4584),
    (-36.2458, 0.508, None),
    (0.0, 0.1016, 1.48),  # 5
    (0.0, 7.62, 1.54),
    (0.0, 0.508, None),
    (66.3194, 22.606, 1.4584),
    (-66.3194, 0.508, None),
    (32.258, 27.178, 1.51),  # 10
    (0.0, 0.254, 1.3),
    (0.0, 5.0038, 1.4584),
    (0.0, 8.061523, None),  # 13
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
print(json.dumps(out))
