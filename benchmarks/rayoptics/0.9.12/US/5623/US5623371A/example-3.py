"""Camera lens, 8 elements, 50 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d12
    1: (1e10, 0.4, 3.0372, 0.5),
    2: (81.041, 1.5, 3.5, 52.2678),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (68.7064, 3.196, 1.803),  # 1
        (-199.4073, d2, None),
        (21.1341, 2.369, 1.7725),
        (32.8751, 1.001, None),
        (164.0109, 1.603, 1.59551),  # 5
        (18.9217, d6, None),
        (0.0, 6.602, None),
        (-13.7437, 1.209, 1.69895),
        (-130.9168, 3.869, 1.7725),
        (-18.401, 0.14, None),  # 10
        (-196.6009, 3.915, 1.81554),
        (-36.0406, d12, None),
        (-126.389, 5.131, 1.717),
        (-26.9157, 1.083, None),
        (-25.7261, 1.8, 1.83481),  # 15
        (-72.1424, 38.507708, None),  # 16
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
