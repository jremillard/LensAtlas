"""Telephoto lens, 16 elements, 392 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (154.557, 14.23, 1.59522),  # 1
    (679.875, 120.54, None),
    (94.858, 14.3, 1.437),
    (-305.077, 0.17, None),
    (-287.52, 1.5, 1.8061),  # 5
    (74.517, 2.79, None),
    (74.499, 11.84, 1.437),
    (0.0, 17.88, None),
    (67.131, 5.78, 1.89286),
    (126.369, 1.51, None),  # 10
    (70.332, 2.0, 1.834),
    (40.254, 10.32, 1.437),
    (136.354, 6.96, None),
    (0.0, 5.0, None),
    (-565.896, 1.6, 1.618),  # 15
    (60.047, 36.49, None),
    (100.609, 1.4, 1.89286),
    (65.898, 7.56, 1.51742),
    (-93.94, 1.0, None),
    (93.498, 5.02, 1.8061),  # 20
    (-121.171, 1.2, 1.53775),
    (36.544, 5.43, None),
    (-82.448, 1.2, 1.72916),
    (68.589, 3.01, None),
    (137.981, 4.68, 1.65412),  # 25
    (-1080.069, 6.25, None),
    (71.025, 10.18, 1.72047),
    (-58.624, 1.5, 1.8081),
    (-358.198, 7.77, None),
    (0.0, 2.2, 1.51633),  # 30
    (0.0, 60.7, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
