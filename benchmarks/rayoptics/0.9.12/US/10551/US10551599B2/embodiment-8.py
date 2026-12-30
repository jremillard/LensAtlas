"""Telephoto lens, 12 elements, 131.1 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (131.189, 10.84, 1.48749),  # 1
    (-264.579, 0.9, None),
    (53.91, 9.8, 1.497),
    (260.718, 3.2, None),
    (-623.694, 3.8, 1.834),  # 5
    (105.942, 2.53, None),
    (63.907, 8.04, 1.497),
    (-609.143, 0.2, None),
    (27.722, 3.23, 1.71736),
    (23.809, 12.3, None),  # 10
    (0.0, 3.97, None),
    (-1002.29, 5.0, 1.84666),
    (-65.695, 1.78, 1.71999),
    (39.69, 21.66, None),
    (-34.937, 2.72, 1.74077),  # 15
    (130.139, 8.68, 1.7725),
    (-43.302, 0.5, None),
    (97.41, 5.67, 1.834),
    (-205.341, 15.0, None),
    (45.104, 2.0, 1.91082),  # 20
    (29.184, 4.64, 1.5927),
    (51.116, 33.12, None),  # 22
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
