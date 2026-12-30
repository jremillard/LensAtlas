"""Camera lens, 9 elements, 1 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.62159, 0.063046, 1.6068),  # 1
    (0.64757, 0.362879, None),
    (-1.64088, 0.236511, 1.58011),
    (-1.31742, 0.1182, None),
    (1.71672, 0.065687, 1.744),  # 5
    (0.6637, 0.252496, None),
    (1.02061, 0.114153, 1.74065),
    (7.24185, 0.086283, None),
    (1.01327, 0.323684, 1.67899),
    (-1.31283, 0.095864, None),  # 10
    (-0.82499, 0.099192, 1.49124),
    (0.92996, 0.050803, None),
    (-7.45722, 0.037581, 1.80512),
    (0.6739, 0.134041, 1.51009),
    (-0.72708, 0.002135, None),  # 15
    (240.7509, 0.068098, 1.70138),
    (-1.62238, 1.3558, None),  # 17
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
