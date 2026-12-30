"""Camera lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (182.84, 17.55, 1.55963),  # 1
    (759.17, 0.41, None),
    (167.27, 5.71, 1.59551),
    (46.301, 19.59, None),
    (146.85, 9.39, 1.60342),  # 5
    (239.1, 5.31, None),
    (227.26, 3.67, 1.691),
    (55.325, 10.03, None),
    (125.15, 59.88, 1.7847),
    (-323.38, 8.98, None),  # 10
    (552.17, 3.67, 1.686),
    (124.22, 19.83, 1.713),
    (-78.877, 4.49, None),
    (-90.814, 4.08, 1.80518),
    (173.22, 3.84, None),  # 15
    (-413.99, 10.06, 1.72),
    (-81.051, 0.41, None),
    (-542.06, 8.62, 1.72),
    (-138.16, 157.86389, None),  # 19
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
