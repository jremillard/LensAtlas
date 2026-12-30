"""Camera lens, 8 elements, 54.999 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (44.6506, 5.7896, 1.7865),  # 1
    (140.5434, 0.1705, None),
    (28.9105, 5.4255, 1.72916),
    (51.5275, 1.8949, None),
    (111.5667, 2.0, 1.68893),  # 5
    (20.9459, 7.0373, None),
    (0.0, 5.0799, None),
    (-30.2712, 2.573, 1.60323),
    (-290.1994, 4.9666, 1.713),
    (-42.2289, 0.84527, None),  # 10
    (33.6138, 7.6346, 1.497),
    (-83.5858, 9.7135, None),
    (97.2164, 7.395, 1.51633),
    (-287.1247, 11.4744, None),
    (-21.7685, 2.0, 1.58267),  # 15
    (-62.2163, 7.019946, None),  # 16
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
