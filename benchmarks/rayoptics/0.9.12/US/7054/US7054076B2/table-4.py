"""Camera lens, 6 elements, 10 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.5  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (9.534, 1.064, 1.744),  # 1
    (55.149, 0.113, None),
    (4.495, 1.429, 1.744),
    (0.0, 0.721, 1.673),
    (2.848, 0.37, None),  # 5
    (0.0, 0.437, None),
    (-4.83, 0.697, 1.673),
    (7.089, 1.2, 1.744),
    (-7.089, 0.126, None),
    (17.624, 2.268, 1.744),  # 10
    (-17.624, 5.298775, None),  # 11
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
