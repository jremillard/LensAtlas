"""Fisheye lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.7033, 0.1305, 1.713),  # 1
    (0.8146, 0.5754, None),
    (2.3433, 0.0979, 1.62041),
    (0.7204, 0.3269, None),
    (1.4258, 0.251, 1.71736),  # 5
    (-8.7833, 0.0063, None),
    (2.8016, 0.1632, 1.59551),
    (-3.3885, 0.0653, 1.744),
    (2.8217, 0.1305, None),
    (0.0, 0.0916, 1.5186),  # 10
    (0.0, 0.1958, None),
    (-4.4012, 0.3269, 1.497),
    (-0.9403, 0.0063, None),
    (3.7044, 0.2943, 1.48749),
    (-0.7556, 0.0916, 1.84666),  # 15
    (-1.4548, 2.324585, None),  # 16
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
