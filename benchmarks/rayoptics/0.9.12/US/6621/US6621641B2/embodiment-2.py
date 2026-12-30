"""Camera lens, 9 elements, 16.67 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.6, 6.0, 1.75729),  # 1
    (194.46, 0.2, None),
    (48.56, 1.64, 1.49027),
    (18.23, 6.67, None),
    (-79.44, 1.51, 1.48996),  # 5
    (16.15, 36.26, None),
    (0.0, 24.19, None),
    (-143.68, 4.68, 1.50258),
    (-40.74, 0.36, None),
    (-2678.29, 2.13, 1.84413),  # 10
    (41.18, 7.87, 1.497),
    (-67.56, 0.2, None),
    (62.84, 7.35, 1.603),
    (-43.51, 2.28, 1.84101),
    (-110.92, 0.2, None),  # 15
    (38.46, 6.19, 1.43425),
    (-103.02, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.51633),
    (0.0, 6.811189, None),  # 20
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
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
