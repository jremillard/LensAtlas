"""Zoom lens, 11 elements, 29 to 130 mm, f/3.5 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (27.49, 11.81, 5.675113),
    2: (7.52, 6.86, 29.288441),
    3: (0.96, 1.16, 77.951548),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-77.07, 1.5, 1.883),  # 1
        (29.44, 1.0, None),
        (31.42, 4.0, 1.75604),
        (357.03, d4, None),
        (39672.43, 2.6, 1.497),  # 5
        (-47.44, 0.16, None),
        (36.47, 3.06, 1.51742),
        (-44.83, 1.02, 1.84666),
        (-296.19, 0.15, None),
        (14.08, 3.6, 1.617),  # 10
        (59.97, 2.5, None),
        (0.0, 0.7, None),
        (-162.46, 2.04, 1.834),
        (13.69, 1.22, None),
        (27.89, 2.6, 1.62045),  # 15
        (-33.64, d16, None),
        (-47.63, 3.0, 1.5927),
        (-18.09, 2.44, None),
        (-17.4, 1.2, 1.72916),
        (-62.93, 4.33, None),  # 20
        (-16.74, 1.2, 1.48749),
        (-36.6, d22, None),  # 22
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
