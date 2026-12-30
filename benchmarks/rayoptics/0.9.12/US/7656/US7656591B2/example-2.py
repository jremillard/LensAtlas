"""Camera lens, 9 elements, 41.2 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d18
    1: (1.01, 7.01, 56.499139),
    2: (7.58, 0.44, 78.420176),
}


def rows(d4, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (71.182, 2.5, 1.7725),  # 1
        (33.485, 5.8, None),
        (102.661, 4.0, 1.75692),
        (-913.364, d4, None),
        (88.128, 2.0, 1.49782),  # 5
        (21.965, 17.0, None),
        (43.206, 4.5, 1.816),
        (628.34, 2.0, 1.57501),
        (59.241, d9, None),
        (59.135, 5.0, 1.603),  # 10
        (-43.39, 3.0, None),
        (0.0, 4.0, None),
        (-28.586, 9.0, 1.71736),
        (72.203, 2.0, None),
        (-101.563, 3.5, 1.49782),  # 15
        (-26.164, 0.1, None),
        (686.431, 3.5, 1.83481),
        (-55.148, d18, None),  # 18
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
