"""Endoscope objective, 6 elements, 1 mm, f/3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3946, 1.88815),  # 1
    (1.0615, 1.1566, None),
    (4.7357, 0.8344, 1.85504),
    (0.0, 0.0395, None),
    (0.0, 0.4736, 1.49557),  # 5
    (0.0, 0.0395, None),
    (0.0, 0.7893, 1.88815),
    (-2.5233, 0.0474, None),
    (0.0, 0.0474, None),
    (0.0, 0.5525, None),  # 10
    (3.9748, 1.0261, 1.88815),
    (-1.7531, 0.4736, 1.97189),
    (0.0, 0.0789, None),
    (0.0, 0.7104, 1.75844),
    (-6.086, 0.3092, None),  # 15
    (0.0, 0.7893, 1.51825),
    (0.0, 0.0158, 1.515),
    (0.0, 0.5525, 1.507),
    (0.0, 0.0, None),  # 19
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
