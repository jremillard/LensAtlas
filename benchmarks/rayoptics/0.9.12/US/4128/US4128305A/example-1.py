"""Mirror lens for image intensifiers, 460 mm, F/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (831.43598, 43.5102, 1.62041),  # 1
    (-1030.62024, 57.912, None),
    (-910.40204, 23.4696, 1.6131),
    (5421.12962, 191.1096, None),
    (-547.80434, 20.6502, 1.53113),  # 5
    (-931.8752, -20.6502, "mirror"),
    (-547.80434, -200.3552, None),
    (-8439.24398, 133.4008, "mirror"),
    (241.98072, 20.6248, 1.62096),
    (148.6916, 19.6342, 1.61484),  # 10
    (186.7281, 4.5974, None),
    (137.80008, 30.4292, 1.62041),
    (1697.04258, 27.4066, None),
    (0.0, 3.175, 1.5168),
    (0.0, 6.0452, None),  # 15
    (0.0, 3.175, 1.5168),
    (0.0, 1.309166, None),  # 17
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
