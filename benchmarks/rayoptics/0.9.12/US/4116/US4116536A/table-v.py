"""Camera lens, 13 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (37.687, 2.5, 1.804),  # 1
    (20.59, 6.32, None),
    (44.147, 2.5, 1.804),
    (22.138, 7.47, None),
    (41.27, 5.1, 1.834),  # 5
    (-99.692, 0.1, None),
    (29.488, 1.5, 1.62),
    (11.914, 3.59, None),
    (121.772, 1.2, 1.804),
    (15.49, 13.27, 1.487),  # 10
    (-15.184, 1.65, None),
    (-20.452, 1.2, 1.64),
    (11.716, 4.1, 1.62),
    (-50.477, 1.5, None),
    (22.659, 7.38, 1.613),  # 15
    (-43.247, 6.13, 1.805),
    (36.689, 1.57, None),
    (-212.451, 1.2, 1.805),
    (23.915, 4.86, 1.569),
    (-20.039, 0.1, None),  # 20
    (422.791, 2.95, 1.804),
    (-41.575, 39.62, None),  # 22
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
