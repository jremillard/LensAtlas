"""Camera lens, 8 elements, not given mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.32  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (12.0, 0.85, 1.772),  # 1
    (6.0, 2.2657, None),
    (-3.0, 0.8521, 1.534),
    (-5.9505, 0.4668, None),
    (39.99, 0.7925, 1.64),  # 5
    (33.6101, 0.2, None),
    (10.0026, 2.7, 1.772),
    (-14.1963, 0.7, None),
    (0.0, 1.8, None),
    (6.8415, 3.2591, 1.534),  # 10
    (-6.8622, 0.2, None),
    (-5.2588, 0.5, 1.64),
    (16.7391, 0.807, None),
    (9.9922, 2.8, 1.535),
    (-5.2009, 0.5023, None),  # 15
    (8.972, 1.3045, 1.534),
    (3.2715, 0.8, None),
    (0.0, 0.4, 1.517),
    (0.0, 1.3, None),
    (0.0, 0.4, 1.517),  # 20
    (0.0, 0.098, None),  # 21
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
out["bf"] = focus(lens)
print(json.dumps(out))
