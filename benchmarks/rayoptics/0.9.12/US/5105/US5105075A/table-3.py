"""Lithography lens for 248.4 nm, 5 times smaller. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (223.62115, 15.0, 1.52113),  # 1
    (-3002.34716, 198.58486, None),
    (447.09682, 8.0, 1.52113),
    (120.41202, 6.85, None),
    (1361.15326, 8.0, 1.52113),  # 5
    (116.03892, 60.0, None),
    (233.10252, 24.0, 1.52113),
    (-194.78245, 1.0, None),
    (183.54325, 20.0, 1.52113),
    (-539.4599, 30.0, None),  # 10
    (68.35126, 27.0, 1.52113),
    (49.48403, 55.0, None),
    (-74.3818, 12.0, 1.52113),
    (121.20157, 30.0, None),
    (-36.94984, 20.0, 1.52113),  # 15
    (-53.05412, 1.0, None),
    (-664.38932, 18.0, 1.52113),
    (-89.10035, 1.0, None),
    (358.30545, 16.5, 1.52113),
    (-215.2059, 1.0, None),  # 20
    (122.34875, 18.5, 1.52113),
    (608.00265, 1.0, None),
    (68.11099, 20.0, 1.52113),
    (103.07287, 73.1419, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
