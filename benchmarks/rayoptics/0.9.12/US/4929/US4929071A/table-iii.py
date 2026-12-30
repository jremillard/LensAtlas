"""Telephoto lens, 10 elements, 1000 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1944.442, 93.749, 1.4565),  # 1
    (-1644.7, 283.323, None),
    (2621.252, 87.499, 1.4565),
    (-842.841, 2.937, None),
    (-815.785, 37.499, 1.697),  # 5
    (-7785.324, 25.508, None),
    (-1200.218, 37.499, 1.697),
    (9621.081, 13.108, None),
    (814.132, 87.499, 1.4565),
    (-1982.644, 615.906, None),  # 10
    (0.0, 261.114, None),
    (290.575, 49.999, 1.4565),
    (-509.072, 15.004, None),
    (-323.019, 25.0, 1.697),
    (-700.858, 19.621, None),  # 15
    (3240.492, 25.0, 1.697),
    (624.813, 12.77, None),
    (391.217, 49.999, 1.4565),
    (-305.38, 71.391, None),
    (-246.544, 25.0, 1.697),  # 20
    (380.407, 14.886, None),  # 21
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
