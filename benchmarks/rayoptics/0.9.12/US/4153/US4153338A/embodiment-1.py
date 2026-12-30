"""Zoom lens, 9 elements, 1 to 1.8889 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d17
    1: (1.29136, 1.1939),
    2: (0.58547, 1.4291),
    3: (0.07186, 1.7523),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (1.7377, 0.0486, 1.6968),  # 1
        (0.679, 0.3506, None),
        (-2.7157, 0.0539, 1.757),
        (2.0895, 0.0053, None),
        (1.2351, 0.1775, 1.66998),  # 5
        (-3.8272, d6, None),
        (2.2116, 0.0833, 1.618),
        (-6.1865, 0.0042, None),
        (1.0978, 0.0833, 1.618),
        (6.0994, 0.0833, None),  # 10
        (0.7667, 0.2083, 1.618),
        (-1.5956, 0.0417, 1.62588),
        (0.8222, 0.1111, None),
        (-2.1127, 0.0417, 1.7495),
        (0.6815, 0.0722, None),  # 15
        (2.0557, 0.0833, 1.60342),
        (-0.8465, d17, None),  # 17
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
