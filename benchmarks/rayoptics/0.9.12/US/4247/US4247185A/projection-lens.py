"""Projection lens of a pocket microfilm reader, 100X, 1.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.053  # no value depends on it
DISTANCE = 93.6982  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (82.6916, 2.9858, 1.591308),  # 1
    (-38.5956, 7.7483, None),
    (12.8025, 1.5, 1.492578),
    (3.8235, 0.9261, None),
    (138.8686, 1.5, 1.492578),  # 5
    (4.3266, 27.1417, None),
    (12.1934, 2.0841, 1.48749),
    (-6.0455, 1.5, 1.717),
    (-11.329, 1.0748, None),
    (0.0, 0.5, None),  # 10
    (6.9698, 1.5, 1.48749),
    (-5.9815, 1.5, 1.78472),
    (-38.7259, 0.5, None),
    (4.3593, 3.8411, 1.7335),
    (0.0, 1.5004, None),  # 15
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
lens = build(ROWS)
out["total_f"] = focal_length(lens)
print(json.dumps(out))
