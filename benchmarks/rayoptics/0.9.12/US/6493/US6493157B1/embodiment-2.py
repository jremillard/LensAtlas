"""Camera lens, 8 elements, 4.74 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.7106, 5.2, 1.833954),  # 1
    (49.4265, 0.2, None),
    (10.2466, 2.21, 1.696775),
    (5.2606, 2.25, None),
    (67.0899, 1.2, 1.785864),  # 5
    (5.6246, 2.3, None),
    (-43.9635, 4.35, 1.846587),
    (-14.3713, 3.94, None),
    (0.0, 1.2, None),
    (7.2097, 3.09, 1.743966),  # 10
    (-7.2097, 1.2, 1.846587),
    (6.799, 0.65, None),
    (42.4006, 2.8, 1.772469),
    (-10.3563, 0.2, None),
    (8.6182, 3.1, 1.804359),  # 15
    (-129.739, 2.0, None),
    (0.0, 2.45, 1.516314),
    (0.0, 1.99, None),
    (0.0, -0.098641, None),  # 19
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[15:-1])
print(json.dumps(out))
