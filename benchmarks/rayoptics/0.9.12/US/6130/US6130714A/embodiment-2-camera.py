"""Camera lens, 9 elements, 4.1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.21  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.335, 1.2, 1.80518),  # 1
    (9.757, 0.44, None),
    (11.554, 3.1, 1.60311),
    (-66.121, 0.7, None),
    (0.0, 0.8, 1.83481),  # 5
    (4.806, 1.69, None),
    (-25.898, 0.8, 1.6968),
    (7.983, 0.1, None),
    (7.247, 1.7, 1.84666),
    (0.0, 10.03, None),  # 10
    (5.953, 1.3, 1.7725),
    (0.0, 1.23, None),
    (-7.328, 0.8, 1.78472),
    (7.328, 0.31, None),
    (-170.0, 1.3, 1.72916),  # 15
    (-7.672, 0.1, None),
    (13.219, 1.5, 1.72916),
    (-10.101, 1.0, None),
    (0.0, 5.0, 1.51633),
    (0.0, 0.4, None),  # 20
    (0.0, 2.5, 1.51633),
    (0.0, 2.0, None),  # 22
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
