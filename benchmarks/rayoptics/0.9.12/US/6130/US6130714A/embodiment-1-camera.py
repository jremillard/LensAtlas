"""Camera lens, 7 elements, 4.24 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (22.0, 2.2, 1.78472),  # 1
    (-167.733, 0.1, None),
    (15.328, 1.0, 1.7725),
    (5.731, 3.89, None),
    (-6.787, 1.5, 1.6516),  # 5
    (-56.816, 11.55, None),
    (11.004, 1.3, 1.755),
    (-40.098, 0.1, None),
    (8.686, 1.4, 1.6968),
    (-15.529, 0.19, None),  # 10
    (-8.663, 0.8, 1.68893),
    (6.178, 1.17, None),
    (41.44, 1.5, 1.7725),
    (-7.889, 0.8, None),
    (0.0, 5.6, 1.51633),  # 15
    (0.0, 0.4, None),
    (0.0, 2.5, 1.51633),
    (0.0, 2.0, None),  # 18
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
