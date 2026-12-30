"""Projection lens for a three-chip mirror projector, 40 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (200.548, 8.998, 1.5168),  # 1
    (-339.167, 0.44, None),
    (144.309, 4.397, 1.58913),
    (63.164, 9.887, None),
    (338.864, 3.517, 1.497),  # 5
    (83.834, 13.026, None),
    (-71.547, 3.517, 1.6727),
    (217.426, 13.262, None),
    (320.664, 8.512, 1.5168),
    (-84.918, 33.543, None),  # 10
    (-465.975, 6.155, 1.72342),
    (-124.991, 0.44, None),
    (70.81, 7.314, 1.63854),
    (0.0, 4.246, None),
    (-111.617, 2.638, 1.497),  # 15
    (72.389, 4.07, None),
    (197.279, 2.198, 1.497),
    (56.031, 6.964, None),
    (-66.585, 2.198, 1.497),
    (4279.727, 22.746, None),  # 20
    (234.753, 6.155, 1.68893),
    (-113.689, 0.44, None),
    (0.0, 51.874, None),
    (-225.015, 7.195, 1.497),
    (-45.823, 3.23, None),  # 25
    (-42.827, 2.638, 1.7859),
    (0.0, 0.925, None),
    (249.857, 8.839, 1.497),
    (-68.63, 0.44, None),
    (130.099, 8.062, 1.497),  # 30
    (-137.475, 21.003, None),
    (-1674.608, 3.517, 1.7859),
    (63.477, 3.208, None),
    (72.886, 9.565, 1.497),
    (-186.634, 3.48, None),  # 35
    (138.054, 5.116, 1.497),
    (0.0, 0.44, None),
    (152.648, 4.779, 1.497),
    (0.0, 9.552, None),
    (0.0, 17.0, 1.5168),  # 40
    (0.0, 0.01, None),
    (0.0, 17.0, 1.5168),
    (0.0, 1.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 4.397, None),  # 45
    (0.0, 2.638, 1.50847),
    (0.0, 0.519, None),  # 47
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
out["image"] = focus(lens)
print(json.dumps(out))
