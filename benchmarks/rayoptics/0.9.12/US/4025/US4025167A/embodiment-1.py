"""Zoom lens, 15 elements, 86.5 to 250 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d27
    1: (1.74, 44.22, 14.46, 58.465841),
    2: (31.76, 27.07, 1.59, 58.461413),
    3: (47.53, 1.03, 11.86, 58.456717),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (138.961, 6.25, 1.48749),  # 1
        (-306.308, 0.58, None),
        (122.382, 5.78, 1.62299),
        (-221.461, 2.4, 1.78472),
        (504.707, d5, None),  # 5
        (-738.315, 1.7, 1.56873),
        (75.815, 1.5, None),
        (718.424, 4.0, 1.7618),
        (-52.778, 1.5, 1.62299),
        (67.332, 4.5, None),  # 10
        (-46.001, 1.7, 1.56384),
        (-253.441, d12, None),
        (177.012, 5.5, 1.618),
        (-35.277, 1.5, 1.72342),
        (-87.628, d15, None),  # 15
        (39.044, 5.67, 1.49831),
        (-1006.691, 0.6, None),
        (32.847, 8.61, 1.54739),
        (-115.909, 0.91, None),
        (-107.102, 2.52, 1.8061),  # 20
        (26.393, 39.0, None),
        (101.736, 7.17, 1.59551),
        (-38.824, 1.5, None),
        (-36.459, 2.0, 1.72),
        (68.595, 3.5, None),  # 25
        (72.873, 5.61, 1.55671),
        (-115.433, d27, None),  # 27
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
