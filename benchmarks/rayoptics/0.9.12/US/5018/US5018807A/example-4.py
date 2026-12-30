"""f-theta scanning lens, 100 mm, F/20, five lenses for 632.8 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (-36.4, 1.55, 1.77861),
    (-17.7, 1.82, None),
    (-14.32, 5.0, 1.61655),
    (160.77, 2.16, None),  # 5
    (-586.93, 5.11, 1.77861),
    (-382.79, 2.87, None),
    (-385.16, 9.44, 1.77861),
    (-31.13, 121.82, None),
    (0.0, 13.4, 1.51462),  # 10
    (-98.98, 10.836, None),  # 11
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
out["f_lens2"] = None  # this program cannot calculate it
out["f_lens5"] = None  # this program cannot calculate it
print(json.dumps(out))
