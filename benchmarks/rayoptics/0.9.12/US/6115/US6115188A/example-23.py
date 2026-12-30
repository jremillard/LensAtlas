"""Telephoto lens, 16 elements, 589.2 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.0, 1.51633),  # 1
    (0.0, 1.5, None),
    (251.57, 18.06, 1.496999),
    (-565.341, 36.4, None),
    (127.178, 17.24, 1.496999),  # 5
    (3165.607, 2.85, None),
    (-995.314, 6.0, 1.785896),
    (172.176, 54.96, None),
    (88.99, 15.69, 1.43387),
    (1046.016, 0.5, None),  # 10
    (70.118, 5.0, 1.51633),
    (53.331, 31.65, None),
    (552.741, 4.54, 1.805181),
    (-210.218, 3.0, 1.834807),
    (120.305, 80.56, None),  # 15
    (0.0, 42.28, None),
    (175.752, 2.0, 1.846658),
    (52.284, 4.74, 1.834807),
    (-491.285, 15.41, None),
    (62.678, 2.94, 1.846658),  # 20
    (-428.512, 1.4, 1.622992),
    (32.785, 4.02, None),
    (-115.123, 1.4, 1.834807),
    (42.784, 2.09, 1.698947),
    (90.355, 3.0, None),  # 25
    (64.558, 3.19, 1.647689),
    (2405.765, 17.63, None),
    (55.309, 7.42, 1.517417),
    (-73.447, 2.0, 1.84666),
    (2099.149, 33.55, None),  # 30
    (0.0, 2.0, 1.51633),
    (0.0, 38.910939, None),  # 32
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
