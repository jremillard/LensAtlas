"""Camera lens, 7 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d13
    1: (1e10, 0.1105, 0.0399, 0.728921),
    2: (2.7434, 0.1433, 0.0072, 1.272276),
}


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (1.0374, 0.0441, 1.60311),  # 1
        (-3.1766, 0.0029, None),
        (0.3886, 0.0509, 1.6968),
        (0.8124, 0.0292, None),
        (11.6038, 0.0783, 1.59551),  # 5
        (0.3103, d6, None),
        (-0.3637, 0.0198, 1.5927),
        (2.8878, 0.0768, 1.6968),
        (-0.5946, 0.0029, None),
        (-4.8265, 0.0438, 1.7725),  # 10
        (-0.5267, d11, None),
        (-0.5765, 0.0297, 1.51633),
        (-0.6648, d13, None),  # 13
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
