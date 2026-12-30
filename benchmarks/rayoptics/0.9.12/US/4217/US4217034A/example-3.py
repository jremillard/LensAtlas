"""Camera lens, 8 elements, 100 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (316.47, 11.04, 1.65844),  # 1
    (1393.72, 0.41, None),
    (92.85, 4.88, 1.65844),
    (46.25, 22.9, None),
    (138.89, 7.4, 1.64),  # 5
    (47.03, 14.92, None),
    (121.6, 35.15, 1.80518),
    (-336.11, 13.02, None),
    (650.28, 16.78, 1.64),
    (-73.21, 0.57, None),  # 10
    (-105.18, 9.64, 1.80518),
    (138.91, 10.46, None),
    (-434.58, 14.61, 1.64),
    (-80.36, 0.41, None),
    (-640.54, 14.12, 1.64),  # 15
    (-115.37, 162.762913, None),  # 16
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
