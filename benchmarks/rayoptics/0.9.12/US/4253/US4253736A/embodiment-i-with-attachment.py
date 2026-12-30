"""Telephoto lens with attachment, 11 elements, 800 mm, f/10.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (224.62, 14.2, 1.43387),  # 1
    (-142.9, 12.48, None),
    (-117.79, 5.0, 1.7859),
    (-909.15, 0.5, None),
    (162.63, 12.2, 1.48749),  # 5
    (-231.47, 80.73, None),
    (34.23, 5.0, 1.58913),
    (31.03, 10.0, None),
    (147.8, 2.2, 1.76182),
    (399.96, 3.3, 1.713),  # 10
    (76.94, 141.51, None),
    (36.41, 1.0, 1.713),
    (18.69, 1.3, None),
    (34.68, 5.55, 1.5927),
    (-31.67, 1.82, None),  # 15
    (-28.63, 1.0, 1.7859),
    (81.63, 9.09, None),
    (115.07, 8.7, 1.50137),
    (-22.67, 0.15, None),
    (-58.78, 1.2, 1.72342),  # 20
    (173.41, 90.578279, None),  # 21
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
