"""Camera lens, 7 elements, 51.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13
    1: (1e10, 16.121, 37.964068),
    2: (354.649, 17.894, 45.649426),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (45.529, 4.8, 1.744),  # 1
        (490.732, 0.1, None),
        (27.052, 5.9, 1.79631),
        (46.072, 1.3, None),
        (87.913, 1.6, 1.69895),  # 5
        (17.602, d6, None),
        (-17.356, 1.0, 1.72825),
        (-500.0, 7.0, 1.80411),
        (-26.968, 0.2, None),
        (-94.634, 4.4, 1.713),  # 10
        (-31.468, 0.1, None),
        (114.654, 2.5, 1.76684),
        (-260.047, d13, None),  # 13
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
