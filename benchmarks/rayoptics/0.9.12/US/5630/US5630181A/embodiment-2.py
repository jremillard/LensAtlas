"""Zoom lens, 11 elements, 39 to 153.985 mm, f/4.48 to 10.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.2722, 2.6695, 17.7728, 7.949948),
    2: (12.6466, 2.1564, 4.7854, 10.0913, 27.53552),
    3: (24.0598, 1.8932, 5.0486, 2.0194, 65.87712),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (50.5516, 4.291, 1.48749),  # 1
        (-40.7258, 1.388, 1.84666),
        (-67.5518, d3, None),
        (-29.3661, 1.01, 1.835),
        (19.6427, 0.884, None),  # 5
        (18.7262, 2.651, 1.80518),
        (-57.9712, 0.631, None),
        (-22.9752, 1.01, 1.835),
        (-125.0045, d9, None),
        (1262.136, 2.019, 1.48749),  # 10
        (-20.5115, d11, None),
        (0.0, 2.272, None),
        (28.1872, 4.418, 1.48749),
        (-11.4974, 1.262, 1.84666),
        (-20.1493, d15, None),  # 15
        (-55.7597, 3.408, 1.84666),
        (-20.0522, 1.557, None),
        (-22.0708, 1.262, 1.835),
        (-80.7679, 4.049, None),
        (-15.2249, 1.515, 1.7725),  # 20
        (-80.3585, d21, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
