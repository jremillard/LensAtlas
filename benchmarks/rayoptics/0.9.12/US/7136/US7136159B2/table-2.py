"""Catadioptric objective for wafer inspection, NA 0.97, 1 mm field. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 11
EPD = 0.77  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-33.497056, 5.689687, 1.499776),  # 1
    (-32.189281, 0.1, None),
    (196.880765, 4.0, 1.499776),
    (25.684572, 6.56021, None),
    (357.899464, 5.0, 1.499776),  # 5
    (-90.078811, 0.1, None),
    (24.037819, 12.75, 1.499776),
    (432.836029, 5.920196, None),
    (-40.013173, 3.25, 1.499776),
    (0.0, 0.0, None),  # 10
    (0.0, 0.0, None),
    (0.0, 10.62412, None),
    (26.394355, 20.0, 1.499776),
    (19.724315, 4.038458, None),
    (128.412673, 9.508548, 1.499776),  # 15
    (-24.741473, 0.1, None),
    (21.128369, 4.0, 1.499776),
    (-155.179382, 10.5, None),
    (0.0, 47.457785, None),
    (0.0, 14.508002, 1.499776),  # 20
    (0.0, -14.508002, "mirror"),
    (0.0, -47.457785, None),
    (75.786086, 47.457785, "mirror"),
    (0.0, 14.508002, 1.499776),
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
