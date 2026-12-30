"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.98647, 0.064579, 1.62299),  # 1
    (0.79363, 0.310662, None),
    (-6.94281, 0.286521, 1.68893),
    (-3.5316, 0.00388, None),
    (0.97595, 0.058213, 1.78443),  # 5
    (0.57542, 0.268147, None),
    (1.02113, 0.157717, 1.744),
    (-5.43523, 0.118089, None),
    (-3.44865, 0.122462, 1.744),
    (-1.62973, 0.178071, 1.6425),  # 10
    (-1.04242, 0.077015, None),
    (1.3131, 0.076984, 1.691),
    (1.40548, 0.126435, None),
    (-0.75532, 0.041384, 1.84666),
    (2.18656, 0.063707, None),  # 15
    (-1.75314, 0.122479, 1.713),
    (-0.6589, 0.002217, None),
    (7.04544, 0.154131, 1.744),
    (-1.39672, 1.2586, None),  # 19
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
