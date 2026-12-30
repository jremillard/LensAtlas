"""Camera lens, 11 elements, 1 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.30888, 0.146023, 1.63854),  # 1
    (1.67033, 0.345755, None),
    (39.89615, 0.236994, 1.6727),
    (-4.54148, 0.201411, None),
    (1.97097, 0.533739, 1.744),  # 5
    (0.77345, 0.832498, None),
    (-0.91924, 0.612625, 1.62299),
    (-1.35576, 0.068815, None),
    (3.8211, 0.281975, 1.62299),
    (-3.60727, 0.003357, None),  # 10
    (1.73153, 0.238336, 1.65844),
    (4.47636, 0.335685, None),
    (2.35943, 0.146023, 1.7847),
    (1.18252, 0.218195, None),
    (11.57274, 0.092313, 1.80518),  # 15
    (1.42579, 0.302116, 1.48749),
    (-3.05708, 0.003357, None),
    (1.86073, 0.194697, 1.65844),
    (-12.08331, 0.003357, None),
    (4.1061, 0.162807, 1.62299),  # 20
    (-47.41549, 1.4095, None),  # 21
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
