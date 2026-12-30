"""Zoom lens, 10 elements, 36.527 to 68.917 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (34.338, 48.30193),
    2: (15.595, 57.80177),
    3: (1.538, 71.2443),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (67.533, 8.2, 1.4911),  # 1
        (293.759, 0.7, None),
        (140.24, 1.5, 1.4911),
        (22.775, 7.0, None),
        (-175.452, 1.5, 1.4911),  # 5
        (32.226, 5.7, None),
        (33.139, 3.9, 1.5914),
        (89.304, d8, None),
        (49.613, 6.5, 1.5014),
        (-28.258, 1.0, 1.5914),  # 10
        (-123.425, 0.1, None),
        (30.907, 3.5, 1.4911),
        (188.671, 0.1, None),
        (22.455, 2.5, 1.6583),
        (39.238, 4.0, None),  # 15
        (209.734, 1.0, 1.7234),
        (18.146, 5.2, None),
        (106.97, 3.8, 1.4911),
        (-35.294, d19, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
