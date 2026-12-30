"""Lens with several focus positions, 8 elements, 85 to 84.78 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (5.98, 4.98, 39.97842),
    2: (1.04, 6.74, 43.167838),
}


def rows(d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (42.478, 5.0, 1.5924),  # 1
        (164.267, 0.1, None),
        (36.618, 5.11, 1.5924),
        (665.712, 0.8, None),
        (174.296, 1.5, 1.6668),  # 5
        (54.801, 5.45, None),
        (-52.405, 1.2, 1.57501),
        (32.552, 8.57, None),
        (-48.596, 3.12, 1.72916),
        (-34.699, 1.0, None),  # 10
        (55.943, 5.8, 1.618),
        (-79.969, d12, None),
        (-71.42, 4.5, 1.65016),
        (-33.466, d14, None),
        (-29.218, 1.5, 1.7859),  # 15
        (-167.924, d16, None),  # 16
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
print(json.dumps(out))
