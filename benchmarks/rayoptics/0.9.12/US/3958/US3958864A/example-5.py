"""Camera lens, 8 elements, 1 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.8588, 0.0566, 1.623),  # 1
    (0.8055, 0.3646, None),
    (-2.7587, 0.553, 1.644),
    (-2.0255, 0.0034, None),
    (0.8573, 0.0601, 1.784),  # 5
    (0.6001, 0.3053, None),
    (0.9508, 0.4842, 1.744),
    (-0.7125, 0.0775, 1.664),
    (-2.5621, 0.23425, None),
    (-0.9797, 0.0434, 1.847),  # 10
    (1.5456, 0.0664, None),
    (-3.037, 0.1024, 1.727),
    (-0.7763, 0.0057, None),
    (63.57, 0.1201, 1.776),
    (-1.326092, 1.2586, None),  # 15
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
