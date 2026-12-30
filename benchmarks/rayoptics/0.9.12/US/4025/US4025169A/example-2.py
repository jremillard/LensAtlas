"""Camera lens, 12 elements, 1 mm, f/1.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.31, 0.146, 1.639),  # 1
    (1.67, 0.346, None),
    (40.0, 0.237, 1.673),
    (-4.535, 0.2014, None),
    (1.971, 0.5338, 1.744),  # 5
    (0.7735, 0.8325, None),
    (-0.9192, 0.1623, 1.623),
    (10.2, 0.0685003, None),
    (9.3805, 0.334851, 1.6204),
    (-1.3728209, 0.0685002, None),  # 10
    (4.0, 0.26642, 1.623),
    (-4.0, 0.00638, None),
    (1.731, 0.25246, 1.658),
    (5.42638, 0.33569, None),
    (2.3605, 0.14605, 1.785),  # 15
    (1.183, 0.21823, None),
    (11.5687, 0.09232, 1.805),
    (1.4258, 0.30382, 1.488),
    (-3.06946, 0.00336, None),
    (1.8595, 0.19465, 1.658),  # 20
    (-12.0749, 0.00336, None),
    (4.10615, 0.1628, 1.623),
    (-47.4162, 1.4095, None),  # 23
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
