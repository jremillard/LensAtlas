"""Zoom lens, 11 elements, 29.1 to 131.79 mm, f/3.5 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (36.13, 7.09, 11.049441),
    2: (13.64, 3.93, 31.166651),
    3: (0.68, 1.17, 78.648712),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-79.23, 1.5, 1.883),  # 1
        (30.26, 1.03, None),
        (32.3, 4.7, 1.75604),
        (368.51, d4, None),
        (40780.69, 2.2, 1.497),  # 5
        (-48.77, 0.16, None),
        (37.49, 3.14, 1.51742),
        (-46.08, 1.05, 1.84666),
        (-304.46, 0.5, None),
        (0.0, 0.3, None),  # 10
        (14.4, 3.7, 1.617),
        (61.65, 3.2, None),
        (-167.0, 2.09, 1.834),
        (14.08, 1.26, None),
        (28.67, 2.67, 1.62045),  # 15
        (-34.36, d16, None),
        (-48.96, 3.08, 1.5927),
        (-18.59, 2.5, None),
        (-17.89, 1.23, 1.72916),
        (-64.69, 4.45, None),  # 20
        (-17.2, 1.23, 1.48749),
        (-37.62, d22, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
