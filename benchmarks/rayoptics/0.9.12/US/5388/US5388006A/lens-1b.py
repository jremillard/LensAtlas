"""Telephoto lens, 9 elements, 400 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (145.575, 17.5, 1.48747),  # 1
    (-253.984, 22.34, None),
    (-171.552, 7.0, 1.61669),
    (342.012, 1.4, None),
    (145.575, 8.0, 1.48747),  # 5
    (622.693, 104.0, None),
    (92.9047, 9.5, 1.55994),
    (-82.6577, 4.0, 1.6903),
    (-611.6719, 7.55, None),
    (159.1559, 3.5, 1.79226),  # 10
    (65.7577, 3.9, None),
    (100.7296, 6.5, 1.65222),
    (-100.4105, 6.9788, None),
    (-79.9348, 2.89, 1.79226),
    (77.2956, 5.0, None),  # 15
    (0.0, 3.93, None),
    (69.6362, 4.5, 1.76847),
    (97.1586, 118.23, None),  # 18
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
