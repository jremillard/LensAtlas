"""Camera lens, 8 elements, not given mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (12.0, 0.9093, 1.772),  # 1
    (5.1925, 2.9845, None),
    (-7.8568, 1.5, 1.534),
    (-7.4973, 0.66, None),
    (-5.0526, 2.4164, 1.64),  # 5
    (-8.9647, 0.2, None),
    (14.3363, 2.9, 1.772),
    (-15.0, 1.7, None),
    (0.0, 3.876, None),
    (8.7221, 2.8, 1.534),  # 10
    (-8.5043, 0.2, None),
    (-5.5859, 0.65, 1.64),
    (16.6008, 0.2, None),
    (5.7327, 1.7056, 1.534),
    (17.4935, 1.031, None),  # 15
    (4.7268, 1.5433, 1.534),
    (4.7723, 1.0201, None),
    (0.0, 0.4, 1.517),
    (0.0, 1.3, None),
    (0.0, 0.4, 1.517),  # 20
    (0.0, 0.1007, None),  # 21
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
