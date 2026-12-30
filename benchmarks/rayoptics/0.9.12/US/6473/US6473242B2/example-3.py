"""Projection lens for three light valves, 75 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (45.62, 4.94, 1.75458),  # 1
    (188.841, 1.98, None),
    (45.808, 3.07, 1.760764),
    (21.248, 35.72, None),
    (-35.052, 11.69, 1.60899),  # 5
    (-145.12, 0.02, None),
    (-143.412, 11.37, 1.59446),
    (-34.459, 11.3, None),
    (-2860.0, 5.95, 1.76167),
    (100.289, 4.97, None),  # 10
    (2159.83, 6.92, 1.59446),
    (-105.04, 0.2, None),
    (91.615, 10.8, 1.59446),
    (-157.292, 1.0, None),
    (0.0, 102.5, 1.51872),  # 15
    (0.0, 3.0, 1.51045),
    (0.0, 26.21146, None),  # 17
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
