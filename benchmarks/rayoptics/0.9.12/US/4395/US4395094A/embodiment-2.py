"""Camera lens, 7 elements, 51.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13
    1: (1e10, 13.623, 38.221056),
    2: (364.224, 16.577, 45.766151),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (59.5, 4.5, 1.77279),  # 1
        (4804.893, 0.15, None),
        (25.448, 5.0, 1.80411),
        (43.781, 1.8, None),
        (78.162, 1.8, 1.64831),  # 5
        (17.822, d6, None),
        (-17.711, 1.65, 1.7552),
        (-200.0, 6.15, 1.78797),
        (-26.332, 0.15, None),
        (-135.239, 4.6, 1.77279),  # 10
        (-33.578, 0.2, None),
        (124.264, 2.15, 1.80411),
        (-82604.571, d13, None),  # 13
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
