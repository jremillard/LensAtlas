"""Camera lens, 9 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.65457, 0.062195, 1.63408),  # 1
    (0.67164, 0.403965, None),
    (-3.40474, 0.30344, 1.66735),
    (-1.85987, 0.055437, None),
    (1.33577, 0.039787, 1.47624),  # 5
    (0.49478, 0.227711, None),
    (0.85798, 0.079477, 1.74265),
    (3.45524, 0.14773, None),
    (1.65951, 0.240255, 1.67291),
    (-1.00365, 0.106584, None),  # 10
    (-0.81464, 0.087768, 1.46415),
    (1.17984, 0.053185, None),
    (-1.89577, 0.036428, 1.80292),
    (0.8152, 0.130001, 1.47489),
    (-0.67026, 0.002175, None),  # 15
    (-16.32765, 0.07437, 1.74334),
    (-1.19479, 1.3529, None),  # 17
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
