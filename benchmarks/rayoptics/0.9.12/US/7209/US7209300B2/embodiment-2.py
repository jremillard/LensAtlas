"""Camera lens, 10 elements, 8.24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.664  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (26.321, 1.5, 1.7725),  # 1
    (10.859, 4.42, None),
    (90.564, 4.72, 1.84666),
    (-48.823, 0.34, None),
    (26.887, 1.0, 1.816),  # 5
    (8.758, 5.07, None),
    (34.492, 10.24, 1.8061),
    (-8.732, 1.0, 1.84666),
    (-13.773, 7.88, None),
    (-8.046, 1.0, 1.6727),  # 10
    (204.499, 6.82, 1.7725),
    (-12.533, 0.1, None),
    (193.274, 1.0, 1.84666),
    (17.163, 0.96, None),
    (52.008, 3.26, 1.618),  # 15
    (-23.889, 0.56, None),
    (16.599, 3.65, 1.7725),
    (-149.938, 1.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 9.810618, None),  # 20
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
