"""Catadioptric objective for wafer inspection, NA 0.98, 2 mm field. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 56.10343, None),
    (172.92817, 6.5, 1.499776),
    (-51.1564, 1.0, None),
    (36.69504, 7.0, 1.499776),  # 5
    (-101.81708, 9.33307, None),
    (-40.11542, 3.0, 1.499776),
    (-131.54232, 32.30953, None),
    (-10.542, 5.29845, 1.499776),
    (-13.00226, 126.3807, None),  # 10
    (-1615.27308, 4.5, 1.499776),
    (60.17164, 7.97588, None),
    (-26045.0, 7.5, 1.499776),
    (-107.86582, 0.1, None),
    (407.32327, 8.0, 1.499776),  # 15
    (-158.71706, 0.1, None),
    (41.13105, 22.90344, 1.499776),
    (476.7402, 8.02351, None),
    (-108.54992, 17.81428, 1.499776),
    (52.28708, 32.71346, None),  # 20
    (744.72666, 17.0, 1.499776),
    (-47.71508, 21.2116, None),
    (112.01284, 7.0, 1.499776),
    (-132.26649, 0.1, None),
    (46.50995, 6.0, 1.499776),  # 25
    (213.25215, 13.0, None),
    (0.0, 51.58643, None),
    (0.0, 26.79611, 1.499776),
    (0.0, -26.79611, "mirror"),
    (0.0, -51.58643, None),  # 30
    (88.23207, 51.58643, "mirror"),
    (0.0, 26.79611, 1.499776),
    (0.0, 0.75, None),  # 33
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
