"""Camera lens, 11 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.9788, 0.185, 1.6968),  # 1
    (9.151, 0.0039, None),
    (1.6948, 0.0818, 1.618),
    (0.5521, 0.2531, None),
    (1.8573, 0.06, 1.618),  # 5
    (0.6791, 0.14, None),
    (18.8399, 0.3053, 1.7557),
    (-4.6715, 0.005, None),
    (1.0595, 0.0633, 1.785),
    (0.6401, 0.1039, None),  # 10
    (0.8793, 0.3134, 1.7003),
    (-3.0738, 0.1143, 1.5725),
    (-2.2163, 0.1552, None),
    (30.7729, 0.0678, 1.80518),
    (1.2956, 0.0569, None),  # 15
    (32.9072, 0.1171, 1.618),
    (-0.9373, 0.0039, None),
    (-6.8533, 0.05, 1.765),
    (1.0961, 0.2027, 1.60311),
    (-1.0057, 1.75, None),  # 20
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
