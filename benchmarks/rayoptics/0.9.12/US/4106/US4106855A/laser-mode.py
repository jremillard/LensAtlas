"""Seeker mirror lens for a camera and a laser detector at once, 76 mm laser path at 1.06 um. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (107.95, 6.35, 1.507),  # 1
    (101.6, 21.59, None),
    (211.9884, 17.78, 1.602),
    (355.4222, 26.67, None),
    (-98.298, 7.493, 1.602),  # 5
    (-98.298, 16.8148, None),
    (-125.5268, 9.5758, 1.569),
    (-170.18, -9.5758, "mirror"),
    (-125.5268, -16.8148, None),
    (-98.298, -7.493, 1.602),  # 10
    (-98.298, -16.8148, None),
    (-101.6, -5.08, 1.507),
    (-44.45, -0.508, None),
    (-17.0942, -9.906, 1.774),
    (-14.2748, -13.97, None),  # 15
    (0.0, -1.016, 1.507),
    (0.0, -3.302, None),  # 17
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
