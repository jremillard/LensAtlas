"""Camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (365.18, 13.766, 1.60311),  # 1
    (2690.575, 0.814, None),
    (159.523, 6.509, 1.62004),
    (58.779, 26.263, None),
    (229.911, 11.187, 1.48749),  # 5
    (64.315, 41.449, None),
    (148.645, 14.238, 1.80518),
    (-974.563, 24.253, None),
    (467.82, 33.622, 1.8061),
    (-119.192, 0.814, None),  # 10
    (-214.961, 20.108, 1.48749),
    (-69.319, 6.102, 1.80518),
    (156.862, 8.01, None),
    (-585.792, 12.436, 1.691),
    (-105.443, 0.814, None),  # 15
    (820.67, 13.018, 1.691),
    (-182.905, 151.395255, None),  # 17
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
