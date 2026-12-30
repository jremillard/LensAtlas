"""f-theta scanning lens, 100 mm, F/20, five lenses for 632.8 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 11.0, None),  # 1
    (-10.5, 1.05, 1.77861),
    (-10.85, 14.59, None),
    (-17.9, 1.0, 1.61655),
    (-201.87, 1.27, None),  # 5
    (-60.73, 3.31, 1.77861),
    (-30.68, 0.1, None),
    (-456.16, 5.5, 1.77861),
    (-35.92, 106.99, None),
    (0.0, 12.68, 1.51462),  # 10
    (-104.67, 18.988, None),  # 11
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
