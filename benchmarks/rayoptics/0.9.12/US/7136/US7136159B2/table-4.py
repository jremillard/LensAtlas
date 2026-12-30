"""Catadioptric objective for wafer inspection, NA 0.99, 1 mm field. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 11
EPD = 0.76  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-35.203096, 5.0, 1.499776),  # 1
    (-32.502313, 0.1, None),
    (222.523869, 4.0, 1.499776),
    (24.420515, 6.583213, None),
    (262.694007, 5.0, 1.499776),  # 5
    (-125.01249, 0.1, None),
    (24.105961, 13.752435, 1.499776),
    (778.092175, 6.309114, None),
    (-38.092856, 3.25, 1.499776),
    (0.0, 0.0, None),  # 10
    (0.0, 0.0, None),
    (0.0, 15.423856, None),
    (34.922533, 20.0, 1.499776),
    (22.96053, 3.322518, None),
    (50.507026, 7.0, 1.499776),  # 15
    (-24.636821, 0.1, None),
    (24.316233, 4.0, 1.499776),
    (2052.1, 10.5, None),
    (0.0, 47.54169, None),
    (0.0, 15.730439, 1.499776),  # 20
    (0.0, -15.730439, "mirror"),
    (0.0, -47.54169, None),
    (76.143722, 47.54169, "mirror"),
    (0.0, 15.730439, 1.499776),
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
