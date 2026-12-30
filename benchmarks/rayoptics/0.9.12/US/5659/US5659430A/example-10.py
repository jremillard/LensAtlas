"""Headset eyepiece with two half-silvered mirrors on thin shells, 10 mm, F/3.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.975, None),  # 1
    (0.0, 0.337, 1.5163),
    (0.0, 1.66, None),
    (-12.2885, 0.168, 1.5163),
    (-12.2885, 3.583, None),  # 5
    (-12.5161, 0.168, 1.5163),
    (-12.5161, -0.168, "mirror"),
    (-12.5161, -3.583, None),
    (-12.2885, -0.168, 1.5163),
    (-12.2885, 0.168, "mirror"),  # 10
    (-12.2885, 3.583, None),
    (-12.5161, 0.168, 1.5163),
    (-12.5161, 0.033, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
