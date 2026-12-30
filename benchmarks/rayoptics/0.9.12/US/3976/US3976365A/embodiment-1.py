"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.3797, 0.1858, 1.72),  # 1
    (6.0515, 0.006, None),
    (1.0602, 0.0697, 1.72),
    (0.538, 0.2313, None),
    (2.5597, 0.065, 1.757),  # 5
    (0.642, 0.0975, None),
    (3.7555, 0.47, 1.61659),
    (80.9316, 0.0046, None),
    (1.1565, 0.065, 1.67),
    (0.676, 0.3864, 1.5934),  # 10
    (-2.0937, 0.1644, None),
    (-18.7474, 0.176, 1.757),
    (-0.9208, 0.0697, 1.80518),
    (2.0162, 0.1092, None),
    (-3.0293, 0.1301, 1.6968),  # 15
    (-0.9252, 0.0046, None),
    (4.4424, 0.1393, 1.6968),
    (-2.2486, 1.75229, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
