"""Camera lens, 9 elements, 16.66 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (33.53, 5.66, 1.76376),  # 1
    (157.75, 0.2, None),
    (35.57, 3.05, 1.4744),
    (16.16, 7.21, None),
    (-75.06, 1.85, 1.49001),  # 5
    (17.14, 37.13, None),
    (0.0, 24.98, None),
    (-802.4, 5.3, 1.50594),
    (-41.86, 0.2, None),
    (-352.77, 2.0, 1.84482),  # 10
    (40.75, 7.7, 1.497),
    (-72.43, 0.2, None),
    (64.43, 7.19, 1.603),
    (-48.21, 2.0, 1.84366),
    (-113.44, 0.2, None),  # 15
    (34.81, 6.1, 1.43425),
    (-150.86, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.51633),
    (0.0, 6.840203, None),  # 20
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
