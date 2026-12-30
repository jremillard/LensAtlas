"""Camera lens, 8 elements, 1 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.285, 0.0671, 1.623),  # 1
    (0.8402, 0.4104, None),
    (-3.5873, 0.4216, 1.697),
    (-2.0361, 0.0825, None),
    (0.8705, 0.0608, 1.744),  # 5
    (0.6098, 0.32, None),
    (1.0472, 0.4897, 1.744),
    (-1.7786, 0.205, 1.6227),
    (-1.2905, 0.18245, None),
    (-1.0304, 0.0417, 1.8467),  # 10
    (1.4005, 0.0744, None),
    (-1.7081, 0.1713, 1.7308),
    (-0.8482, 0.00355, None),
    (4.4726, 0.1295, 1.729),
    (-1.384946, 1.2587, None),  # 15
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
