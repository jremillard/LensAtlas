"""Telescope objective with mirrors for 100 mm, F/7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (33.247, 2.0, 1.51821),  # 1
    (56.014, 13.0, None),
    (-29.907, 1.8, 1.51633),
    (-46.175, -1.8, "mirror"),
    (-29.907, -12.0, None),  # 5
    (-21.739, -1.0, 1.58215),
    (56.014, -2.0, 1.51821),
    (33.247, -0.6, 1.58904),
    (-26.574, 0.6, "mirror"),
    (33.247, 2.0, 1.51821),  # 10
    (56.014, 1.0, 1.58215),
    (-21.739, 8.0, None),
    (-9.746, 4.0, 1.6516),
    (-29.907, 1.8, 1.51633),
    (-46.175, 10.88824, None),  # 15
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
