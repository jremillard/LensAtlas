"""Wide-angle lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (242.62, 21.86, 1.6935),  # 1
    (417.07, 0.55, None),
    (125.42, 8.2, 1.64),
    (62.58, 22.79, None),
    (104.56, 8.2, 1.67),  # 5
    (64.1, 11.38, None),
    (100.38, 8.2, 1.713),
    (67.32, 9.95, None),
    (101.93, 5.47, 1.713),
    (69.36, 9.57, None),  # 10
    (159.73, 23.39, 1.69895),
    (-348.08, 0.82, None),
    (426.77, 5.47, 1.804),
    (47.22, 45.11, 1.62374),
    (-72.21, 8.75, None),  # 15
    (-111.52, 44.94, 1.84666),
    (464.87, 3.28, None),
    (-278.28, 14.59, 1.618),
    (-80.52, 0.82, None),
    (-533.62, 15.58, 1.618),  # 20
    (-110.31, 202.156264, None),  # 21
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
