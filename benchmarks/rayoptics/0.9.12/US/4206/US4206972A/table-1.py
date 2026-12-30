"""Camera lens, 10 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5618, 0.064, 1.51678),  # 1
    (1.2451, 0.008, None),
    (0.3873, 0.091, 1.56606),
    (13.2801, 0.032, 1.53187),
    (0.259, 0.178, None),  # 5
    (1.9199, 0.072, 1.56606),
    (-0.1922, 0.024, 1.56028),
    (0.3049, 0.0642, 1.58213),
    (-24.0242, 0.0698, None),
    (-0.3543, 0.044, 1.67764),  # 10
    (-3.912, 0.1077, 1.62554),
    (-0.3965, 0.0898, None),
    (1.5288, 0.108, 1.59424),
    (-1.0407, 0.4791, None),
    (-0.5618, 0.048, 1.51859),  # 15
    (-5.6313, 0.0391, None),
    (0.0, 0.064, 1.54983),
    (0.0, 0.000432, None),  # 18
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
