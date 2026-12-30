"""Telephoto lens, 10 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (75.4815, 6.0, 1.60311),  # 1
    (449.9478, 0.1948, None),
    (46.148, 7.8, 1.497),
    (-863.7624, 2.8, None),
    (-256.0298, 3.2, 1.68893),  # 5
    (66.045, 2.3992, None),
    (59.0703, 5.2, 1.497),
    (-275.9274, 12.7999, None),
    (-107.6214, 2.8, 1.68893),
    (-40.2998, 2.4, 1.51633),  # 10
    (105.0318, 2.8, None),
    (278.4266, 2.0, 1.51633),
    (32.7893, 15.2, None),
    (33.8541, 3.2, 1.734),
    (-103.6635, 1.2043, None),  # 15
    (-58.1818, 1.2, 1.58144),
    (26.2954, 1.2, None),
    (45.2421, 2.8, 1.734),
    (698.4416, 30.659469, None),  # 19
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
