"""Fisheye projection lens with an image inside, 25 elements, 1.3989 mm, f/2.9014. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.07  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7.9324, 1.0, 2.0509),  # 1
    (4.4576, 1.5035, None),
    (5.0519, 0.5, 2.0509),
    (2.0907, 0.9303, None),
    (37.6989, 1.2612, 1.7704),  # 5
    (-1.7486, 0.5, 1.759),
    (35.3518, 0.341, None),
    (-30.0907, 2.5472, 1.497),
    (-3.495, 0.15, None),
    (-40.424, 2.3237, 1.497),  # 10
    (-6.3563, 0.15, None),
    (-39.2536, 2.1303, 1.67393),
    (-7.8147, 0.8206, None),
    (-6.0564, 0.5, 1.8362),
    (-8.3851, 0.1499, None),  # 15
    (24.1986, 1.5782, 1.71554),
    (-77.9892, 0.1498, None),
    (8.3592, 2.7484, 1.84637),
    (-51.7298, 0.7458, None),
    (-14.3469, 7.0, 1.83654),  # 20
    (-58.6946, 1.8673, None),
    (-4.7134, 0.7167, 1.51986),
    (-7.1756, 0.15, None),
    (-7.8307, 0.8426, 1.59253),
    (12.3746, 3.5876, None),  # 25
    (-15.1189, 2.0324, 1.81727),
    (-7.8148, 0.4441, None),
    (25.9487, 3.0, 1.80384),
    (-13.9007, 0.6763, None),
    (9.5056, 1.5989, 1.78487),  # 30
    (20.1911, 1.6362, None),
    (-8.4659, 0.8727, 1.80875),
    (4.116, 1.8936, 1.49685),
    (28.2847, 1.0005, None),
    (11.2595, 1.5262, 1.83469),  # 35
    (-8.2988, 0.1517, None),
    (40.9267, 0.5017, 1.60869),
    (4.5469, 0.3546, None),
    (6.3457, 1.4921, 1.7225),
    (-3.6567, 0.5002, 1.73175),  # 40
    (4.8153, 0.3989, None),
    (0.0, 0.1507, None),
    (4.0519, 2.3584, 1.84113),
    (2.551, 1.8697, 1.497),
    (-11.584, 1.2761, None),  # 45
    (4.7605, 2.0581, 1.72932),
    (5.1065, 1.0, None),
    (0.0, 0.8, 1.5168),
    (0.0, 1.18223, None),  # 49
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
