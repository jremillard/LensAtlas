"""Camera lens, 9 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.706, 0.307, 1.713),  # 1
    (5.132, 0.005, None),
    (1.179, 0.148, 1.834),
    (0.641, 0.269, None),
    (6.669, 0.102, 1.834),  # 5
    (0.639, 0.422, None),
    (4.174, 0.268, 1.8061),
    (-1.89, 0.322, None),
    (-1.126, 0.161, 1.48749),
    (-0.77, 1.269, None),  # 10
    (-5.377, 0.309, 1.48749),
    (-0.724, 0.121, 1.84666),
    (-1.642, 0.008, None),
    (171.607, 0.211, 1.48749),
    (-1.82, 0.008, None),  # 15
    (4.19, 0.193, 1.7725),
    (-5.518, 0.684, None),
    (0.0, 1.345, 1.5168),
    (0.0, -0.000994, None),  # 19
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
