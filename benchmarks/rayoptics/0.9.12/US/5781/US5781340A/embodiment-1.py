"""Camera lens, 6 elements, 84.813 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (42.3999, 8.8, 1.76684),  # 1
    (223.2006, 0.2, None),
    (32.605, 7.8, 1.719999),
    (59.9741, 1.6, None),
    (111.1726, 3.2, 1.784702),  # 5
    (21.4904, 8.6, None),
    (0.0, 19.1865, None),
    (-24.5559, 2.4, 1.625882),
    (-115.0208, 2.0, None),
    (-71.2481, 5.0, 1.6935),  # 10
    (-29.7539, -1.0, None),
    (0.0, 1.2, None),
    (82.8155, 5.0, 1.76684),
    (-140.4708, 38.2936, None),  # 14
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
