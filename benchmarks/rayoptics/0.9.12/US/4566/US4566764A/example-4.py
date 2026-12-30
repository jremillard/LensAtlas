"""Camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (213.988, 13.866, 1.58913),  # 1
    (757.984, 0.407, None),
    (115.437, 6.514, 1.69895),
    (47.643, 21.658, None),
    (414.827, 11.195, 1.48749),  # 5
    (68.735, 18.197, None),
    (145.876, 42.746, 1.80518),
    (-260.739, 12.091, None),
    (-149.613, 38.675, 1.7495),
    (-93.185, 0.814, None),  # 10
    (676.625, 31.795, 1.62041),
    (-79.535, 6.107, 1.80518),
    (180.516, 5.822, None),
    (-33892.296, 13.434, 1.691),
    (-114.652, 0.814, None),  # 15
    (762.03, 12.213, 1.691),
    (-370.144, 149.090509, None),  # 17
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
