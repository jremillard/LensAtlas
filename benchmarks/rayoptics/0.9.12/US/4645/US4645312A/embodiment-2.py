"""Camera lens, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (52.1997, 5.8063, 1.816),  # 1
    (59.0464, 0.3334, None),
    (29.9107, 7.3346, 1.816),
    (45.754, 5.3342, None),
    (131.7944, 2.9031, 1.76182),  # 5
    (23.8092, 2.5548, None),
    (33.5841, 7.8093, 1.72),
    (-84.0763, 2.9162, 1.51633),
    (79.807, 2.3225, None),
    (0.0, 14.1832, None),  # 10
    (609.6062, 8.3347, 1.7725),
    (-139.941, 5.5168, None),
    (-133.1382, 6.6678, 1.5927),
    (-354.2207, 40.570526, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
