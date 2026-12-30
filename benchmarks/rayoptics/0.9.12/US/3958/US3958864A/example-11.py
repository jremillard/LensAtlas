"""Camera lens, 10 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.06896, 0.274276, 1.62299),  # 1
    (26.81329, 0.116872, None),
    (4.11457, 0.103334, 1.62299),
    (0.75189, 0.406824, None),
    (-2.67095, 0.527744, 1.63854),  # 5
    (-1.66321, 0.001945, None),
    (0.79976, 0.109386, 1.744),
    (0.61121, 0.345903, None),
    (0.99589, 0.326579, 1.744),
    (-1.35427, 0.100093, 1.67003),  # 10
    (9.44666, 0.076459, None),
    (-4.6844, 0.165648, 1.70181),
    (-1.24868, 0.134524, None),
    (-1.08993, 0.047369, 1.84666),
    (1.41522, 0.071779, None),  # 15
    (-13.44784, 0.107141, 1.713),
    (-0.92784, 0.006631, None),
    (3.60922, 0.143634, 1.78831),
    (-2.87824, 1.2621, None),  # 19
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
