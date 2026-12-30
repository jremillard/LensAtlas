"""Telephoto lens, 11 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.6493, 9.8969, 1.497),  # 1
    (-233.4347, 0.2021, None),
    (50.309, 5.9794, 1.617),
    (192.5768, 3.0103, None),
    (-408.8411, 2.8866, 1.65412),  # 5
    (33.941, 2.8866, None),
    (41.2077, 5.6082, 1.497),
    (747.8051, 14.211, None),
    (-79.7637, 3.5052, 1.734),
    (-49.0299, 2.0619, 1.4645),  # 10
    (69.9918, 4.31, None),
    (626.3769, 3.299, 1.68893),
    (-40.7052, 1.6495, 1.51742),
    (30.5153, 18.122, None),
    (63.0751, 3.0928, 1.7725),  # 15
    (-44.3549, 1.2371, None),
    (-41.3072, 1.2371, 1.62004),
    (29.8059, 2.7629, 1.6779),
    (-231.6445, 1.6495, None),
    (0.0, 1.0309, 1.51633),  # 20
    (0.0, 30.99655, None),  # 21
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
