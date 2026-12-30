"""Camera lens, 14 elements, 39.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (73.918, 11.0, 1.55235),
    (-510.28, 16.0, None),
    (27.982, 8.5, 1.84676),
    (20.684, 5.36, None),  # 5
    (74.989, 2.4, 1.62299),
    (29.427, 7.3, None),
    (-29.64, 2.0, 1.74402),
    (62.643, 3.41, None),
    (0.0, 5.5, 1.49702),  # 10
    (-41.269, 0.1, None),
    (334.97, 3.5, 1.74956),
    (109.02, 9.954, None),
    (67.317, 8.0, 1.49702),
    (-58.715, 0.1, None),  # 15
    (35.738, 10.0, 1.80819),
    (45.643, 9.0, None),
    (0.0, 9.7, None),
    (-48.001, 3.8, 1.74956),
    (38.404, 9.0, 1.49702),  # 20
    (-57.049, 4.2, None),
    (-258.52, 5.0, 1.72053),
    (39.811, 8.5, 1.49702),
    (-59.566, 0.1, None),
    (93.729, 7.0, 1.60314),  # 25
    (-244.06, 0.1, None),
    (45.643, 4.5, 1.76206),
    (-381.29, 2.138, None),
    (0.0, 7.6, None),
    (0.0, 33.0, 1.60863),  # 30
    (0.0, 13.2, 1.51682),
    (0.0, 0.86, None),
    (0.0, 1.0, None),
    (0.0, 0.000262, None),  # 34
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
