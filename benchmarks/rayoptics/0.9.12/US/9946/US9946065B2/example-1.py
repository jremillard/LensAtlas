"""Zoom lens, 15 elements, 392.65 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (213.406, 17.49, 1.5927),  # 1
    (-744.182, 32.02, None),
    (115.001, 23.0, 1.43387),
    (-356.27, 0.31, None),
    (-347.207, 3.8, 1.7876),  # 5
    (211.329, 10.0, None),
    (91.746, 13.57, 1.43387),
    (899.717, 1.0, None),
    (69.524, 6.0, 1.48749),
    (50.681, 25.39, None),  # 10
    (-617.793, 6.74, 1.92286),
    (-110.542, 2.6, 1.8217),
    (111.977, 67.17, None),
    (0.0, 10.0, None),
    (85.641, 5.67, 1.7443),  # 15
    (1871.71, 2.05, 1.82693),
    (-2324.897, 10.16, None),
    (87.907, 2.92, 1.90335),
    (1264.786, 1.71, 1.66155),
    (44.216, 3.73, None),  # 20
    (-195.875, 1.63, 1.90207),
    (73.612, 10.63, None),
    (100.684, 5.04, 1.56472),
    (11254.788, 19.98, None),
    (114.866, 9.34, 1.735),  # 25
    (-71.428, 1.91, 1.87317),
    (-251.303, 8.98, None),
    (0.0, 2.2, 1.51633),
    (0.0, 63.03, None),  # 29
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[26:-1])
print(json.dumps(out))
