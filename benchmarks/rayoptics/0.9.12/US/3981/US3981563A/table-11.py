"""Camera lens, 11 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.9788, 0.185, 1.6968),  # 1
    (9.6126, 0.0039, None),
    (1.7523, 0.0818, 1.618),
    (0.5683, 0.2531, None),
    (2.3818, 0.06, 1.63854),  # 5
    (0.7262, 0.1404, None),
    (-325.4129, 0.2378, 1.76182),
    (-4.9327, 0.005, None),
    (0.9649, 0.0633, 1.7745),
    (0.6444, 0.1039, None),  # 10
    (0.8746, 0.2905, 1.70154),
    (-41.6475, 0.02, None),
    (3.0291, 0.0969, 1.56873),
    (-8.2265, 0.1324, None),
    (2.676, 0.0662, 1.80518),  # 15
    (1.206, 0.0807, None),
    (-9.2062, 0.05, 1.8075),
    (0.9022, 0.2, 1.60311),
    (-1.0544, 0.0039, None),
    (-5.5427, 0.13, 1.618),  # 20
    (-0.9747, 1.75, None),  # 21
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
