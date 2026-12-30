"""Projection lens, 14 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.7128, 0.5601, 1.7923),  # 1
    (9.5327, 0.2037, None),
    (2.4934, 0.163, 1.7259),
    (1.5179, 0.3291, None),
    (2.9417, 0.1222, 1.7725),  # 5
    (1.4286, 0.5599, None),
    (-3.3143, 0.1018, 1.8467),
    (3.3868, 0.974, None),
    (-13.2042, 0.3361, 1.5163),
    (-2.1896, 2.0555, None),  # 10
    (3.4063, 0.0937, 1.5635),
    (2.3421, 0.1886, 1.8052),
    (-198.5832, 0.9672, None),
    (3.9366, 0.3613, 1.7283),
    (-0.926, 0.0937, 1.6889),  # 15
    (1.7647, 0.1023, None),
    (-182.0326, 0.4086, 1.4875),
    (-0.8297, 0.0937, 1.8467),
    (-2.1482, 0.6652, None),
    (-5.3824, 0.299, 1.713),  # 20
    (-1.8421, 0.0122, None),
    (4.5873, 0.5039, 1.7489),
    (-1.7965, 0.1018, 1.8467),
    (-8.1451, 0.7044, None),
    (0.0, 1.7436, 1.5163),  # 25
    (0.0, -0.000614, None),  # 26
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
