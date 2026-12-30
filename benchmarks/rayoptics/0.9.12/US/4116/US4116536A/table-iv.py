"""Camera lens, 13 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (34.666, 2.5, 1.804),  # 1
    (19.851, 6.18, None),
    (40.109, 2.5, 1.804),
    (21.32, 6.14, None),
    (40.941, 5.53, 1.834),  # 5
    (-114.274, 0.1, None),
    (28.479, 1.5, 1.62),
    (11.576, 3.46, None),
    (124.245, 1.2, 1.804),
    (15.67, 12.61, 1.487),  # 10
    (-14.946, 1.12, None),
    (-23.332, 1.2, 1.64),
    (11.206, 4.27, 1.62),
    (-74.899, 1.86, None),
    (24.76, 7.978, 1.613),  # 15
    (-51.619, 6.797, 1.805),
    (45.297, 1.755, None),
    (-69.165, 1.2, 1.805),
    (27.831, 4.9, 1.569),
    (-19.614, 0.1, None),  # 20
    (125.497, 3.29, 1.804),
    (-42.886, 39.62, None),  # 22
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
