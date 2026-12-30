"""Mapping lens, f = 300 inches, F/20, field 40 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2111.545104, 101.6, 1.484939),  # 1
    (2687.88609, 999.026298, None),
    (994.611854, 101.6, 1.484939),
    (1527.390773, 6.401486, None),
    (1093.061263, 46.565769, 1.693272),  # 5
    (810.718241, 867.176142, None),
    (-9096.771519, 101.6, 1.484939),
    (-1756.390188, 12.7, 1.693272),
    (-19368.841145, 2.54, None),
    (0.0, 2.54, None),  # 10
    (-26452.060609, 101.6, 1.693272),
    (-4086.954361, 101.6, 1.484939),
    (-3415.286134, 73.013976, None),
    (-3148.481917, 47.120505, 1.693272),
    (-2762.00108, 38.1, None),  # 15
    (-1180.646534, 45.252716, 1.484939),
    (-1258.651001, 190.046661, None),
    (-1278.744763, 61.232085, 1.484939),
    (-1107.684373, 6440.319352, None),  # 19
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
