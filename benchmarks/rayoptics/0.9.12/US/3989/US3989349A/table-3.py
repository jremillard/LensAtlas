"""Camera lens, 6 elements, 1.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.074  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.18, 0.21, 1.717),  # 1
    (-3.655, 0.01, None),
    (0.955, 0.42, 1.657),
    (-1.513, 0.17, 1.805),
    (2.066, 0.08, None),  # 5
    (-2.166, 0.76, 1.847),
    (1.064, 0.15, None),
    (5.136, 0.23, 1.713),
    (-1.036, 0.01, None),
    (0.922, 0.23, 1.658),  # 10
    (-12.883, 0.2863799, None),  # 11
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
