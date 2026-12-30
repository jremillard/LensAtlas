"""Light field camera optics of a microscope, first example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (70.2797, 8.25, 1.48749),  # 1
    (-46.3398, 3.0129, 1.801),
    (-133.0073, 1.0398, None),
    (62.4945, 6.0, 1.801),
    (-62.6703, 1.5, 1.65412),  # 5
    (38.1588, 9.3728, None),
    (0.0, 23.0, 1.51633),
    (0.0, 79.13, None),
    (-29.1265, 3.0, 1.51633),
    (-37.7186, 1.0, None),  # 10
    (162.5227, 3.0, 1.6398),
    (48.6267, 6.5, 1.51633),
    (-50.9241, 170.1219, None),
    (51.3286, 2.6, 1.497),
    (215.1066, 10.0, None),  # 15
    (0.0, 2.0, 1.51633),
    (0.0, 10.0, None),
    (24.2804, 3.0115, 1.78472),
    (47.9341, 13.2756, None),
    (28.3335, 1.0272, 1.6398),  # 20
    (12.7677, 3.1345, None),
    (13.1581, 6.4123, 1.497),
    (-20.3492, 8.3922, 1.78472),
    (61.2789, 31.4873, None),
    (-12.121, 3.4473, 1.6398),  # 25
    (-96.9333, 13.7561, None),
    (-33.2466, 4.4938, 1.78472),
    (-25.3688, 0.6925, None),
    (9634.5724, 3.996, 1.78472),
    (-48.5903, 47.3463, None),  # 30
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
