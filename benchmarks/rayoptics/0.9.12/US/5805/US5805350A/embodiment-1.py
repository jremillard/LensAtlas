"""Wide-angle zoom lens for projection television, wide-angle end, 11 elements, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.188, 0.115, 1.65844),  # 1
    (41.539, 0.006, None),
    (1.08, 0.125, 1.48749),
    (0.531, 0.182, None),
    (-2.253, 0.05, 1.48749),  # 5
    (0.548, 0.079, None),
    (0.6, 0.116, 1.84666),
    (0.818, 0.537, None),
    (1.306, 0.076, 1.84666),
    (0.451, 0.132, 1.702),  # 10
    (-1.655, 0.509, None),
    (6.247, 0.075, 1.72916),
    (-1.135, 0.059, None),
    (-2.577, 0.047, 1.58144),
    (0.866, 0.084, None),  # 15
    (2.467, 0.059, 1.80518),
    (1.486, 0.301, None),
    (3.214, 0.107, 1.72916),
    (-4.627, 0.006, None),
    (2.096, 0.174, 1.62041),  # 20
    (-2.531, 0.138, None),
    (0.0, 0.912, 1.51633),
    (0.0, 0.259832, None),  # 23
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
