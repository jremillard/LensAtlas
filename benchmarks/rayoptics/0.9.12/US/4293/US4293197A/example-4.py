"""Camera lens, 8 elements, 100.25 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (27.638, 3.94, 1.497),  # 1
    (-489.625, 0.03, None),
    (23.812, 3.18, 1.497),
    (98.143, 1.69, None),
    (-1647.706, 1.44, 1.8061),  # 5
    (24.546, 0.03, None),
    (14.079, 4.1, 1.497),
    (43.692, 15.25, None),
    (-14.68, 1.2, 1.79952),
    (5.635, 0.0, None),  # 10
    (5.635, 2.3, 1.5927),
    (-25.015, 9.74, None),
    (-9.497, 0.69, 1.883),
    (-20.143, 0.0, None),
    (-20.143, 2.8, 1.69895),  # 15
    (-9.089, 13.650381, None),  # 16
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
