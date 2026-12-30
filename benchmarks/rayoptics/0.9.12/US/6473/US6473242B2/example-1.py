"""Projection lens for three light valves, 60.2 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (78.384, 4.94, 1.79179),  # 1
    (562.587, 1.58, None),
    (41.942, 3.17, 1.75844),
    (20.235, 35.72, None),
    (-43.355, 11.62, 1.61669),  # 5
    (-148.966, 0.02, None),
    (-147.165, 11.37, 1.59446),
    (-34.892, 11.3, None),
    (-304.558, 3.95, 1.76167),
    (115.937, 2.97, None),  # 10
    (908.371, 6.92, 1.59446),
    (-82.687, 0.8, None),
    (90.233, 9.88, 1.59446),
    (-168.25, 1.0, None),
    (0.0, 102.5, 1.51872),  # 15
    (0.0, 3.0, 1.51045),
    (0.0, 23.78961, None),  # 17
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
out["bf_air"] = focus(lens)
print(json.dumps(out))
