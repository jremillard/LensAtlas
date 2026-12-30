"""Telephoto lens, 6 elements, 9.526 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.8, 1.883),  # 1
    (0.0, 0.6, None),
    (0.0, 4.1182, 1.8061),
    (0.0, 5.824, 1.8061),
    (0.0, 4.2, 1.8061),  # 5
    (0.0, 1.24452, None),
    (12.438, 2.3374, 1.48749),
    (-9.3097, 1.0, 1.84666),
    (-26.4386, 0.15, None),
    (8.8271, 1.7608, 1.883),  # 10
    (61.0949, 0.08, None),
    (0.0, 0.03, None),
    (0.0, 1.6, 1.514),
    (0.0, 0.15, None),
    (7.6343, 1.0197, 1.883),  # 15
    (3.4606, 2.3058, 1.48749),
    (-448.4619, 1.50841, None),
    (-6.6428, 2.0, 1.883),
    (0.0, 0.03, 1.51),
    (0.0, 1.0, 1.61062),  # 20
    (0.0, 0.01, 1.52),  # 21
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
