"""Zoom lens, 9 elements, 28.51 to 60 mm, f/3.58 to 7.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (9.082, 5.308845),
    2: (4.927, 16.23047),
    3: (1.491, 35.239522),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-25.388, 1.32, 1.65844),  # 1
        (-156.695, 1.8, None),
        (19.75, 2.94, 1.60342),
        (-146.97, 1.72, None),
        (-15.786, 1.22, 1.801),  # 5
        (35.907, 0.11, None),
        (41.019, 4.42, 1.58913),
        (-13.393, 0.1, None),
        (18.228, 3.8, 1.57099),
        (-11.757, 1.2, 1.7859),  # 10
        (-34.27, 0.8, None),
        (0.0, d12, None),
        (-49.372, 3.3, 1.6393),
        (-12.43, 0.1, None),
        (-15.452, 1.2, 1.65844),  # 15
        (-152.47, 4.94, None),
        (-9.446, 1.8, 1.6968),
        (-31.784, d18, None),  # 18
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
