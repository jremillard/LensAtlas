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
    2: (4772.8, 3.2),
    3: (565.318, 20.29),
}


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (70.709, 7.09, 1.6968),  # 1
        (1072.545, 0.2, None),
        (41.111, 11.93, 1.5924),
        (130.062, 4.29, None),
        (407.601, 10.37, 1.71736),  # 5
        (24.287, 6.64, None),
        (0.0, 6.31, None),
        (-35.407, 2.32, 1.58144),
        (38.907, 7.59, 1.72916),
        (-57.457, 0.2, None),  # 10
        (172.273, 4.28, 1.7847),
        (-109.229, d12, None),
        (99.307, 2.4, 1.61293),
        (45.275, 4.07, None),
        (59.745, 4.99, 1.48749),  # 15
        (-7020.083, 41.13, None),  # 16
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
