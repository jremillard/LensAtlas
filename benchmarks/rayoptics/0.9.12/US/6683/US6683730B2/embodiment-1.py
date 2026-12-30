"""Zoom lens, 9 elements, 1 to 2.16 mm, f/1.5 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d6, d19
    1: (3.852, 1.916, 1.447536),
    2: (0.763, 0.514, 2.850394),
}


def rows(d5, d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (9.921, 0.278, 1.834),  # 1
        (1.98, 1.333, None),
        (-4.847, 0.25, 1.48749),
        (3.208, 0.767, 1.84666),
        (18.836, d5, None),  # 5
        (0.0, d6, None),
        (9.439, 0.461, 1.713),
        (-6.869, 0.028, None),
        (5.39, 0.542, 1.8061),
        (-20.029, 0.292, None),  # 10
        (-3.736, 0.25, 1.80518),
        (11.094, 0.789, None),
        (21.438, 0.547, 1.801),
        (-4.219, 0.028, None),
        (3.303, 0.25, 1.84666),  # 15
        (1.678, 1.17, 1.497),
        (-79.926, 0.0, None),
        (0.0, 0.972, 1.49782),
        (0.0, d19, None),  # 19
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
