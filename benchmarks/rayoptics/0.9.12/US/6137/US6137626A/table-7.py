"""Oil immersion condenser for polarizing microscopes, NA 1.3, with rectifier, Table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.80518),  # 1
    (37.86, 0.5, None),
    (37.86, 8.0, 1.80518),
    (0.0, 6.0, None),
    (0.0, 4.0, 1.51633),  # 5
    (38.63, 0.5, None),
    (38.63, 8.0, 1.51633),
    (0.0, 8.4, None),
    (43.66, 9.0, 1.56873),
    (-21.71, 1.9, 1.78472),  # 10
    (-61.47, 0.3, None),
    (12.79, 6.4, 1.58913),
    (24.9, 0.3, None),
    (7.07, 8.0, 1.62041),
    (-34.01, 1.1, 1.72825),  # 15
    (0.0, 0.5, 1.515),
    (0.0, 1.2, 1.5233),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
