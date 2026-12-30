"""Camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d16
    1: (0.201, 1.594874),
    2: (0.18, 1.69694),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (2.153, 0.203, 1.487),  # 1
        (17.462, 0.004, None),
        (1.481, 0.082, 1.697),
        (0.52, 0.368, None),
        (1.513, 0.061, 1.487),  # 5
        (0.547, 0.163, None),
        (1.231, 0.225, 1.753),
        (-7.445, d8, None),
        (0.0, 0.225, 1.669),
        (-0.758, 0.065, None),  # 10
        (-0.877, 0.174, 1.805),
        (2.056, 0.057, None),
        (-6.073, 0.169, 1.607),
        (-0.836, 0.004, None),
        (4.717, 0.154, 1.64),  # 15
        (-1.71, d16, None),  # 16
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
