"""Fisheye lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.1421, 0.1299, 1.713),  # 1
    (0.7439, 0.5688, None),
    (1.4389, 0.0938, 1.618),
    (0.7998, 0.3313, None),
    (7.0679, 0.125, 1.805),  # 5
    (0.0, 0.0063, None),
    (1.5149, 0.3588, 1.59551),
    (-0.7304, 0.0969, 1.6228),
    (4.403, 0.0806, None),
    (0.0, 0.0938, 1.581),  # 10
    (0.0, 0.1875, None),
    (-3.5894, 0.05, 1.58144),
    (1.2959, 0.25, 1.63854),
    (-1.0011, 0.0063, None),
    (3.1647, 0.2919, 1.48749),  # 15
    (-0.7778, 0.0913, 1.80518),
    (-1.9458, 2.21286, None),  # 17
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
