"""Camera lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (371.604, 6.42, 1.58913),  # 1
    (4967.735, 0.22, None),
    (74.335, 3.33, 1.48749),
    (39.447, 17.78, None),
    (147.007, 2.89, 1.48749),  # 5
    (46.904, 20.98, None),
    (131.647, 35.56, 1.72),
    (-1950.662, 8.82, None),
    (264.867, 24.44, 1.72),
    (-89.404, 3.84, None),  # 10
    (-170.222, 13.04, 1.80518),
    (117.564, 6.16, None),
    (-194.538, 5.76, 1.83481),
    (-79.969, 0.22, None),
    (-24683.0, 2.67, 1.80518),  # 15
    (203.211, 10.0, 1.804),
    (-194.169, 136.660103, None),  # 17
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
