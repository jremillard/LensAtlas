"""Camera lens, 4 elements, 6.1 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.3  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (8.033, 2.1, 1.84224),  # 1
    (3.548, 1.2, None),
    (-987.27, 1.5, 1.85504),
    (-26.373, 3.4, None),
    (0.0, 2.2, None),  # 5
    (25.892, 2.0, 1.80831),
    (-4.003, 0.2, None),
    (-3.495, 0.6, 1.85504),
    (-5.249, 0.0, None),
    (0.0, 4.2, 1.51825),  # 10
    (0.0, 6.110866, None),  # 11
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
out["bf_lens"] = None  # this program cannot calculate it
print(json.dumps(out))
