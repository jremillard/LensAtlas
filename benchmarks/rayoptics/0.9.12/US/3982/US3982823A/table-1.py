"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.709, 0.0707, 1.64328),  # 1
    (0.88, 0.2743, None),
    (2.5246, 0.1646, 1.58913),
    (-9.0518, 0.0661, None),
    (1.3704, 0.0536, 1.651),  # 5
    (0.4995, 0.2571, None),
    (1.1928, 0.0821, 1.7552),
    (3.4759, 0.0357, None),
    (3.6293, 0.6179, 1.6779),
    (-0.8696, 0.1536, None),  # 10
    (-0.885, 0.0611, 1.62004),
    (1.5573, 0.1036, None),
    (-1.4292, 0.0357, 1.80518),
    (2.0409, 0.1654, 1.7725),
    (-0.7961, 0.0036, None),  # 15
    (3.2359, 0.1361, 1.7725),
    (-2.3112, 1.3346, None),  # 17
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
