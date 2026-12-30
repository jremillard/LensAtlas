"""Photographic lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (301.607, 13.76, 1.691),  # 1
    (1212.076, 0.816, None),
    (182.18, 6.531, 1.64769),
    (61.267, 23.251, None),
    (227.384, 15.528, 1.497),  # 5
    (63.042, 38.787, None),
    (142.748, 18.965, 1.80518),
    (-2384.811, 19.524, None),
    (442.244, 35.571, 1.8061),
    (-116.353, 0.816, None),  # 10
    (-199.132, 26.982, 1.48749),
    (-64.941, 6.123, 1.80518),
    (175.424, 8.046, None),
    (-370.617, 12.193, 1.691),
    (-99.491, 0.816, None),  # 15
    (653.557, 15.785, 1.691),
    (-171.02, 149.4885, None),  # 17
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
