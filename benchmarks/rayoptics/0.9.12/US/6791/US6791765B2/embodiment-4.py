"""Camera lens, 16 elements, 5.1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.631, 2.0, 1.88299),  # 1
    (27.76, 8.7, None),
    (49.26, 1.9, 1.816),
    (30.557, 6.37, None),
    (74.057, 1.8, 1.816),  # 5
    (37.052, 6.82, None),
    (235.435, 9.61, 1.48749),
    (-40.203, 2.05, None),
    (203.085, 14.45, 1.48749),
    (-35.532, 0.12, None),  # 10
    (-86.641, 1.7, 1.88299),
    (25.267, 5.07, None),
    (101.753, 16.08, 1.7215),
    (-19.721, 2.0, 1.497),
    (23.119, 32.69, None),  # 15
    (136.138, 1.96, 1.72915),
    (16.985, 6.14, 1.5927),
    (-94.538, 5.4, None),
    (0.0, 23.86, None),
    (211.813, 9.0, 1.48749),  # 20
    (-32.152, 1.0, None),
    (-92.782, 2.0, 1.88299),
    (37.256, 8.0, 1.497),
    (-53.375, 1.0, None),
    (93.692, 2.0, 1.88299),  # 25
    (32.504, 7.0, 1.497),
    (-74.126, 0.12, None),
    (30.818, 6.5, 1.48749),
    (-127.097, 0.0, None),
    (0.0, 33.0, 1.60859),  # 30
    (0.0, 13.2, 1.5168),
    (0.0, 9.61, None),  # 32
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
