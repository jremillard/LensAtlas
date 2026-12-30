"""Camera lens, 6 elements, 22.239 to 27.222 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d11
    1: (3.99, 6.05, 22.65063),
    2: (2.41, 7.63, 22.56587),
    3: (5.28, 4.76, 22.58142),
}


def rows(d3, d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 5.94, None),  # 1
        (23.118, 2.6, 1.48749),
        (-55.761, d3, None),
        (-11.096, 2.3, 1.80518),
        (-6.486, 1.3, 1.60342),  # 5
        (21.275, d6, None),
        (0.0, 3.2, 1.834),
        (-21.479, 0.3, None),
        (19.23, 4.5, 1.7725),
        (-13.947, 1.8, 1.80518),  # 10
        (44.846, d11, None),  # 11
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
