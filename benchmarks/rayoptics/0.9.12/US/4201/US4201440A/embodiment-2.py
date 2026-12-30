"""Micro film lens for 365 nm, 1/10, NA 0.30, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-1.7856, 0.2148, 1.64089),  # 1
    (1.2886, 0.3436, 1.64083),
    (-38.9024, 1.3916, None),
    (41.5498, 0.2792, 1.64083),
    (-3.4487, 0.0086, None),  # 5
    (2.515, 0.3651, 1.64083),
    (-11.3553, 0.0041, None),
    (1.4984, 0.2645, 1.64083),
    (2.745, 0.0041, None),
    (1.0711, 0.235, 1.64083),  # 10
    (1.3387, 0.0041, None),
    (0.8123, 0.3942, 1.58016),
    (-3.4653, 0.0828, 1.67357),
    (0.3485, 0.2898, None),
    (-1.1694, 0.1469, 1.67357),  # 15
    (-2.0685, 0.0335, None),
    (-1.9939, 0.0726, 1.5493),
    (0.456, 0.1597, 1.66596),
    (-0.8228, 0.0282, None),
    (0.4608, 0.2804, 1.50405),  # 20
    (0.6119, 0.01768292, None),  # 21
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
