"""Wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (158.34, 22.06, 1.58913),  # 1
    (409.746, 0.49, None),
    (127.456, 4.412, 1.80518),
    (52.943, 16.667, None),
    (98.876, 4.412, 1.713),  # 5
    (49.861, 17.158, None),
    (441.194, 15.197, 1.74),
    (-105.396, 6.373, 1.7481),
    (52.453, 25.001, 1.62004),
    (-980.431, 0.98, None),  # 10
    (149.516, 17.648, 1.62004),
    (-490.215, 6.373, None),
    (-378.198, 17.648, 1.6172),
    (-79.366, 17.648, None),
    (-110.298, 17.158, 1.78797),  # 15
    (-78.434, 5.392, 1.7847),
    (229.911, 4.902, None),
    (-441.194, 13.236, 1.56384),
    (-80.886, 0.49, None),
    (416.683, 13.726, 1.59319),  # 20
    (-149.978, 188.821497, None),  # 21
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
