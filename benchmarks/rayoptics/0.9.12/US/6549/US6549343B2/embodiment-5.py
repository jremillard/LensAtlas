"""Camera lens, 8 elements, 94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (1e10, 1.2),
    2: (4775.31, 3.23),
    3: (564.89, 20.62),
}


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (74.416, 6.44, 1.72916),  # 1
        (462.635, 0.2, None),
        (43.202, 13.21, 1.618),
        (207.495, 4.13, None),
        (1306.596, 10.99, 1.71736),  # 5
        (24.659, 6.52, None),
        (0.0, 5.21, None),
        (-38.253, 2.2, 1.56732),
        (34.357, 7.71, 1.6779),
        (-65.96, 0.42, None),  # 10
        (152.37, 4.46, 1.8061),
        (-98.173, d12, None),
        (71.77, 2.4, 1.6668),
        (45.912, 6.49, None),
        (71.293, 3.78, 1.54814),  # 15
        (356.017, 39.63, None),  # 16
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
print(json.dumps(out))
