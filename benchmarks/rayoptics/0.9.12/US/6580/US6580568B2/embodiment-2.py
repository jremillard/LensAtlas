"""Telephoto lens, 7 elements, 292.49 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (104.239, 7.848, 1.48749),  # 1
    (-261.923, 0.5, None),
    (70.888, 8.019, 1.497),
    (-2988.251, 1.422, None),
    (-337.621, 3.2, 1.66998),  # 5
    (92.178, 26.855, None),
    (3217.733, 2.8, 1.65412),
    (58.862, 8.611, None),
    (70.27, 4.039, 1.80518),
    (131.369, 28.265, None),  # 10
    (5471.285, 4.463, 1.61772),
    (-83.875, 13.466, None),
    (0.0, 24.419, None),
    (-60.849, 2.5, 1.79952),
    (-152.822, 117.593718, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
