"""Camera lens, 8 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.8875, 0.0558, 1.623),  # 1
    (0.7626, 0.3876, None),
    (-2.4, 0.4348, 1.645),
    (-1.6645, 0.01, None),
    (0.8518, 0.062, 1.744),  # 5
    (0.61, 0.3232, None),
    (0.8942, 0.5194, 1.744),
    (-0.707, 0.1008, 1.669),
    (-2.3013, 0.1462, None),
    (-0.9297, 0.0421, 1.847),  # 10
    (1.3678, 0.0692, None),
    (-2.8018, 0.0967, 1.732),
    (-0.8018, 0.0033, None),
    (148.81, 0.131, 1.742),
    (-1.175335, 1.2587, None),  # 15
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
