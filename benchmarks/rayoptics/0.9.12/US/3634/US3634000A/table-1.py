"""Camera lens, 11 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.29775, 0.06828, 1.51633),  # 1
    (0.61125, 0.21736, None),
    (0.89057, 0.05678, 1.51633),
    (0.43467, 0.28924, None),
    (0.52622, 0.31583, 1.67786),  # 5
    (-0.63863, 0.01869, 1.60562),
    (0.27184, 0.00489, None),
    (0.2828, 0.12722, 1.55115),
    (28.73676, 0.06181, None),
    (4.87763, 0.12794, 1.55361),  # 10
    (-0.29168, 0.00331, None),
    (-0.2828, 0.01869, 1.61293),
    (0.56805, 0.15238, 1.66446),
    (-5.11339, 0.11788, 1.67786),
    (-0.62426, 0.27429, None),  # 15
    (-0.44284, 0.05247, 1.72825),
    (-0.70771, 0.20744, None),
    (-0.53779, 0.06397, 1.58913),
    (-0.90718, 0.3160087, None),  # 19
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
