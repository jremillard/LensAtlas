"""Zoom lens, 13 elements, 67 to 194 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.225, 36.487, 12.025, 44.12),
    2: (23.88, 23.179, 2.679, 44.12),
    3: (37.188, 0.524, 12.025, 44.12),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (126.289, 2.2, 1.78472),  # 1
        (57.106, 6.3, 1.6228),
        (1616.56, 0.15, None),
        (85.153, 4.4, 1.6228),
        (-2726.243, d5, None),  # 5
        (-201.941, 1.48, 1.734),
        (23.917, 3.2, 1.78472),
        (36.601, 4.5, None),
        (-57.526, 1.48, 1.72),
        (93.55, 0.65, None),  # 10
        (67.273, 3.0, 1.78472),
        (-886.652, d12, None),
        (128.789, 5.95, 1.51823),
        (-31.218, 1.59, 1.78472),
        (-53.43, d15, None),  # 15
        (35.564, 4.4, 1.62012),
        (-1685.808, 1.9, None),
        (-315.291, 1.96, 1.78472),
        (156.572, 46.57, None),
        (-20.109, 1.96, 1.7725),  # 20
        (-35.524, 0.29, None),
        (125.208, 4.0, 1.53172),
        (-86.763, d23, None),  # 23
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
