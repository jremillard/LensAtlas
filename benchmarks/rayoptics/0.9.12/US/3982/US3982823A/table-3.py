"""Camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.4927, 0.0563, 1.66672),  # 1
    (0.7418, 0.1336, None),
    (1.4464, 0.1542, 1.62041),
    (27.1473, 0.0704, None),
    (1.1989, 0.0423, 1.6779),  # 5
    (0.4236, 0.2714, None),
    (1.2905, 0.0648, 1.80518),
    (34.2692, 0.0423, None),
    (24.0238, 0.3358, 1.58913),
    (-0.7445, 0.107, None),  # 10
    (-0.9866, 0.2268, 1.6727),
    (1.682, 0.0507, None),
    (-1.1886, 0.0338, 1.80518),
    (3.9876, 0.1183, 1.7725),
    (-0.7141, 0.0042, None),  # 15
    (8.6313, 0.0901, 1.7725),
    (-1.472, 1.446, None),  # 17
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
