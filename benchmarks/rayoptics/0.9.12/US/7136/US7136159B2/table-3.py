"""Catadioptric objective for wafer inspection, NA 0.98, 1 mm field. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 11
EPD = 0.77  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-34.690724, 5.0, 1.499776),  # 1
    (-32.508483, 0.1, None),
    (251.168193, 4.0, 1.499776),
    (25.262657, 6.670812, None),
    (512.120638, 5.0, 1.499776),  # 5
    (-85.950636, 0.1, None),
    (24.03021, 13.002285, 1.499776),
    (386.838892, 6.258149, None),
    (-38.824067, 3.25, 1.499776),
    (0.0, 0.0, None),  # 10
    (0.0, 0.0, None),
    (0.0, 13.615825, None),
    (28.596934, 20.0, 1.499776),
    (20.398707, 3.564297, None),
    (53.168289, 8.560685, 1.499776),  # 15
    (-25.471785, 0.1, None),
    (24.150867, 4.0, 1.499776),
    (-265.293182, 10.5, None),
    (0.0, 47.439408, None),
    (0.0, 14.890298, 1.499776),  # 20
    (0.0, -14.890298, "mirror"),
    (0.0, -47.439408, None),
    (75.80846, 47.439408, "mirror"),
    (0.0, 14.890298, 1.499776),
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
