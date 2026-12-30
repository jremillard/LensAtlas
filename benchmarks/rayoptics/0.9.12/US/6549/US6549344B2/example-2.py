"""Camera lens, 7 elements, 1 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.003, 0.11, 1.51633),  # 1
    (1.686, 0.62, None),
    (4.449, 0.34, 1.71735),
    (-7.878, 0.03, None),
    (2.336, 0.11, 1.58913),  # 5
    (0.78, 0.91, None),
    (0.0, 0.57, None),
    (-7.553, 0.91, 1.743),
    (-1.821, 0.17, None),
    (0.0, 0.45, None),  # 10
    (-21.581, 0.11, 1.80517),
    (1.178, 0.8, 1.744),
    (-3.715, 0.11, None),
    (2.29, 0.4, 1.713),
    (51.572, 0.0, None),  # 15
    (0.0, 0.23, 1.51633),
    (0.0, 1.5, None),  # 17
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
