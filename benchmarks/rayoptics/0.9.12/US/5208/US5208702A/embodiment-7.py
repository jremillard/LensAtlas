"""Endoscope objective, 5 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2486, 1.883),  # 1
    (0.584, 0.6133, None),
    (3.4956, 0.6906, 1.7859),
    (-1.1967, 0.0663, None),
    (0.0, 0.221, 1.52287),  # 5
    (0.0, 0.0166, None),
    (0.0, 0.6077, 1.52),
    (0.0, 0.4807, None),
    (6.0669, 0.7238, 1.60311),
    (-0.847, 0.1989, 1.84666),  # 10
    (-2.2459, 0.8729, None),
    (2.7182, 0.453, 1.72916),
    (0.0, 0.8287, 1.54814),
    (0.0, 0.221, 1.52287),
    (0.0, -0.095905, None),  # 15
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
