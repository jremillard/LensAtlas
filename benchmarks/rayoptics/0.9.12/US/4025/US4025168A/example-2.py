"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (289.392, 19.538, 1.618),  # 1
    (1571.489, 0.351, None),
    (124.137, 4.209, 1.51633),
    (58.58, 27.466, None),
    (227.68, 3.823, 1.51823),  # 5
    (72.324, 28.027, None),
    (0.0, 5.262, 1.51633),
    (0.0, 0.702, None),
    (131.43, 45.636, 1.80518),
    (-2280.062, 10.523, None),  # 10
    (449.881, 30.518, 1.7859),
    (-118.956, 5.648, 1.80518),
    (145.38, 14.663, None),
    (-285.05, 4.209, 1.80518),
    (209.766, 29.606, 1.7725),  # 15
    (-105.195, 0.351, None),
    (267.581, 21.608, 1.83481),
    (-370.142, 133.794, None),  # 18
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:8]))
out["f_b"] = focal_length(build(ROWS[0:13]))
print(json.dumps(out))
