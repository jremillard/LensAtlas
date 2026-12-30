"""Camera lens, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.7817, 0.2433, 1.6516),  # 1
    (3.4447, 0.0054, None),
    (1.1695, 0.0811, 1.8061),
    (0.611, 0.3103, None),
    (1.8022, 0.0541, 1.8061),  # 5
    (0.7048, 0.1854, None),
    (7.2191, 0.1768, 1.78472),
    (-10.3874, 0.0054, None),
    (1.1716, 0.0541, 1.66755),
    (0.6349, 0.0746, None),  # 10
    (1.3307, 0.0811, 1.757),
    (0.5316, 0.614, 1.64769),
    (-0.8921, 0.1081, None),
    (-2.2067, 0.3563, 1.7432),
    (-0.8404, 0.0811, 1.80518),  # 15
    (3.2781, 0.0438, None),
    (-1.9646, 0.1351, 1.618),
    (-0.8301, 0.0054, None),
    (-8.1453, 0.1514, 1.618),
    (-1.1405, 2.000147, None),  # 20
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
