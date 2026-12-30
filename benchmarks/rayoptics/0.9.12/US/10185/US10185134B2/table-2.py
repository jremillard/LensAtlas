"""Lens in the form of a ball with a thin air gap as stop, 12 mm, f/2.5, 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10.477, 5.506, 1.696),  # 1
    (4.971, 0.24, None),
    (4.731, 2.331, 2.0033),
    (2.4, 0.005, None),
    (2.395, 4.79, 1.79952),  # 5
    (-2.395, 0.01, 1.56),
    (-2.405, 2.331, 2.0033),
    (-4.736, 0.78, None),
    (-5.516, 3.703, 1.8061),
    (-9.219, 0.793, None),  # 10
    (-10.012, 2.0, 1.54),
    (-12.012, 0.01, 1.56),  # 12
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
out["image"] = focus(lens)
print(json.dumps(out))
