"""Night vision lens, 10 elements, 161 mm, f/1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (253.352, 10.16, 1.55671),  # 1
    (1086.865, 0.5, None),
    (201.378, 26.47, 1.53996),
    (-746.813, 5.72, 1.7495),
    (489.155, 0.5, None),  # 5
    (167.019, 22.61, 1.60738),
    (-601.153, 5.72, 1.62096),
    (200.507, 144.02, None),
    (53.592, 9.91, 1.55671),
    (-137.789, 3.56, 1.75693),  # 10
    (-410.218, 1.22, None),
    (0.0, 1.84, None),
    (0.0, 3.0, 1.54739),
    (0.0, 39.507, 1.69895),
    (0.0, 2.03, None),  # 15
    (3034.027, 3.05, 1.80518),
    (56.165, 3.963, None),  # 17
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
out["bf"] = focus(lens)
print(json.dumps(out))
