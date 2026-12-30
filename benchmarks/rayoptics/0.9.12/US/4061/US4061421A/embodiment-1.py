"""Camera lens, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.9603, 0.2435, 1.6516),  # 1
    (3.6956, 0.0054, None),
    (1.3287, 0.0812, 1.8061),
    (0.6476, 0.3884, None),
    (1.2674, 0.0541, 1.8061),  # 5
    (0.6552, 0.1477, None),
    (6.2049, 0.1823, 1.78472),
    (-10.4225, 0.0054, None),
    (1.1, 0.0541, 1.6675),
    (0.5763, 0.0741, None),  # 10
    (1.4141, 0.0812, 1.757),
    (0.5532, 0.5843, 1.64769),
    (-0.7845, 0.1055, None),
    (-1.6733, 0.3706, 1.7432),
    (-0.7836, 0.0812, 1.80518),  # 15
    (3.7807, 0.0438, None),
    (-1.9328, 0.1353, 1.618),
    (-0.7769, 0.0054, None),
    (-5.9327, 0.1515, 1.618),
    (-1.173, 2.015352, None),  # 20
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
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)]))
out["bf"] = focus(lens)
print(json.dumps(out))
