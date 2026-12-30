"""Camera lens, 11 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (162.85, 9.95, 1.60311),  # 1
    (-481.46, 0.19, None),
    (69.84, 8.71, 1.6968),
    (183.45, 0.19, None),
    (57.27, 11.19, 1.744),  # 5
    (141.91, 1.24, None),
    (202.94, 1.87, 1.78472),
    (43.52, 9.08, None),
    (359.82, 6.22, 1.834),
    (-124.35, 1.87, 1.6968),  # 10
    (303.48, 3.73, None),
    (-215.52, 1.87, 1.6172),
    (51.69, 24.25, None),
    (-45.96, 2.49, 1.78472),
    (-621.79, 7.46, 1.7725),  # 15
    (-62.39, 0.25, None),
    (-443.75, 5.19, 1.7859),
    (-79.47, 0.25, None),
    (71.66, 6.95, 1.6968),
    (-554.43, 47.730889, None),  # 20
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
