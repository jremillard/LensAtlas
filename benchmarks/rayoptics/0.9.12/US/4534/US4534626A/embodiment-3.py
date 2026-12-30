"""Telephoto lens, 11 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.7405, 8.6598, 1.4565),  # 1
    (-259.0883, 0.2021, None),
    (46.3425, 6.8041, 1.618),
    (218.5592, 3.0103, None),
    (-2292.0957, 2.8866, 1.65412),  # 5
    (33.3375, 2.8866, None),
    (41.5626, 5.6082, 1.497),
    (345.6092, 14.205, None),
    (-80.4007, 3.5052, 1.734),
    (-48.8973, 2.0619, 1.4645),  # 10
    (73.0621, 4.076, None),
    (387.0852, 3.299, 1.68893),
    (-41.6552, 1.6495, 1.51742),
    (29.362, 18.3, None),
    (59.3546, 3.0928, 1.734),  # 15
    (-43.3501, 1.2371, None),
    (-41.1688, 1.2371, 1.61293),
    (29.1501, 2.7629, 1.6779),
    (-250.4883, 1.6495, None),
    (0.0, 1.0309, 1.51633),  # 20
    (0.0, 30.99618, None),  # 21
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
out["f_b"] = None  # this program cannot calculate it
out["f_c"] = None  # this program cannot calculate it
print(json.dumps(out))
