"""Zoom lens, 14 elements, 38 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (84.075, 2.0, 1.824),  # 1
    (35.07, 10.644, 1.487),
    (0.0, 0.2, None),
    (42.216, 7.293, 1.64),
    (-551.202, 1.417, None),  # 5
    (3577.318, 1.5, 1.773),
    (22.455, 4.403, None),
    (-36.651, 1.5, 1.697),
    (23.13, 4.494, 1.847),
    (305.162, 27.789, None),  # 10
    (182.035, 3.349, 1.805),
    (-83.526, 0.2, None),
    (31.013, 6.56, 1.487),
    (-39.407, 1.5, 1.789),
    (83.438, 19.239, None),  # 15
    (24.898, 5.344, 1.592),
    (131.219, 4.888, None),
    (51.764, 1.5, 1.805),
    (22.511, 1.477, None),
    (32.129, 6.196, 1.599),  # 20
    (-44.403, 6.0, None),
    (-18.935, 1.2, 1.764),
    (31.004, 7.807, 1.692),
    (-31.715, 38.596006, None),  # 24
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
