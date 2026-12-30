"""Camera lens, 10 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5553, 0.072, 1.53187),  # 1
    (1.2827, 0.0096, None),
    (0.3951, 0.0882, 1.59424),
    (2.0119, 0.0298, 1.53187),
    (0.2572, 0.186, None),  # 5
    (2.4195, 0.072, 1.62508),
    (-0.1898, 0.024, 1.61637),
    (0.4003, 0.0626, 1.62508),
    (36.2323, 0.056, None),
    (-0.3539, 0.04, 1.61685),  # 10
    (-1.7639, 0.104, 1.59424),
    (-0.4231, 0.0842, None),
    (1.761, 0.112, 1.59424),
    (-0.8211, 0.4858, None),
    (-0.5616, 0.0464, 1.51859),  # 15
    (-4.4928, 0.032, None),
    (0.0, 0.072, 1.51859),
    (0.0, 0.000179, None),  # 18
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
