"""Camera lens, 12 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.40773, 0.06773, 1.52088),  # 1
    (0.64601, 0.15506, None),
    (0.8093, 0.05644, 1.61272),
    (0.44316, 0.30661, None),
    (0.53348, 0.11958, 1.6668),  # 5
    (1.1622, 0.22175, 1.66755),
    (-0.58504, 0.01693, 1.61659),
    (0.26232, 0.00815, None),
    (0.2768, 0.12996, 1.55232),
    (-7.5015, 0.06209, None),  # 10
    (9.08195, 0.13175, 1.56384),
    (-0.29219, 0.00264, None),
    (-0.28565, 0.01693, 1.58215),
    (0.5755, 0.13957, 1.65128),
    (25.53558, 0.12504, 1.64328),  # 15
    (-0.66308, 0.28465, None),
    (-0.43336, 0.05193, 1.72342),
    (-0.65051, 0.19993, None),
    (-0.52868, 0.06435, 1.52944),
    (-1.08893, 0.3101518, None),  # 20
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
