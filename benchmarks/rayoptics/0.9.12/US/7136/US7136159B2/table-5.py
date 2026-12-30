"""Catadioptric objective for wafer inspection, NA 0.97, 4 mm field. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 12
EPD = 0.88  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-49.313195, 7.0, 1.499776),  # 1
    (-48.825209, 0.1, None),
    (75.954248, 5.5, 1.499776),
    (34.364908, 5.563965, None),
    (80.813499, 17.86713, 1.499776),  # 5
    (39.762098, 10.928315, None),
    (102.036933, 8.0, 1.499776),
    (-255.018249, 0.1, None),
    (29.518372, 21.076921, 1.499776),
    (2837.5, 1.775488, None),  # 10
    (0.0, 0.0, None),
    (0.0, 6.140712, None),
    (-43.892944, 39.00022, 1.499776),
    (-48.033761, 8.316604, None),
    (106.289831, 6.0, 1.499776),  # 15
    (-68.034207, 0.1, None),
    (34.18163, 4.5, 1.499776),
    (-10338.0, 12.0, None),
    (0.0, 55.056163, None),
    (5404.7, 19.061584, 1.499776),  # 20
    (0.0, -19.061584, "mirror"),
    (5404.7, -55.056163, None),
    (89.730011, 55.056163, "mirror"),
    (5404.7, 19.061584, 1.499776),
    (0.0, 0.5, None),  # 25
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
