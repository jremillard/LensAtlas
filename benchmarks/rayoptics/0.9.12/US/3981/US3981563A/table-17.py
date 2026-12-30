"""Camera lens, 10 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.5589, 0.185, 1.72),  # 1
    (7.0118, 0.0039, None),
    (2.0037, 0.0976, 1.6388),
    (0.5842, 0.2844, None),
    (1.838, 0.06, 1.60311),  # 5
    (0.859, 0.1088, None),
    (39.2124, 0.2375, 1.68893),
    (-5.7157, 0.005, None),
    (1.1156, 0.0638, 1.7495),
    (0.5684, 0.1134, None),  # 10
    (0.8307, 0.3934, 1.66998),
    (-2.251, 0.1465, None),
    (-34.9996, 0.1692, 1.62004),
    (-0.9833, 0.0678, 1.80518),
    (1.68, 0.0569, None),  # 15
    (-10.4578, 0.139, 1.62135),
    (-0.7438, 0.0039, None),
    (-5.5062, 0.1006, 1.6388),
    (-1.308, 1.75, None),  # 19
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
