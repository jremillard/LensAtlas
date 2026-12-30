"""Camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.53019, 0.12, 1.60717),  # 1
    (3.407, 0.01, None),
    (0.55556, 0.05, 1.6935),
    (0.37037, 0.18, None),
    (1.35156, 0.04, 1.6935),  # 5
    (0.4929, 0.16, None),
    (-3.33333, 0.2, 1.64769),
    (-2.0, 0.01, None),
    (1.1921, 0.24, 1.72825),
    (-4.52667, 0.11, None),  # 10
    (-1.96067, 0.05, 1.76182),
    (0.66973, 0.12, 1.77252),
    (1.60718, 0.06, None),
    (-1.92023, 0.1, 1.62041),
    (-0.65381, 0.01, None),  # 15
    (8.31732, 0.14, 1.51633),
    (-0.80733, 1.56, None),  # 17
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
