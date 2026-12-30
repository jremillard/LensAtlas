"""Camera lens, 13 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.713, 0.16, 1.623),  # 1
    (1.794, 0.948, None),
    (22.89, 0.345, 1.623),
    (-18.05, 0.006, None),
    (4.793, 0.13, 1.691),  # 5
    (1.822, 0.545, None),
    (11.46, 0.321, 1.785),
    (-14.25, 0.003, None),
    (2.823, 0.123, 1.713),
    (1.378, 0.462, None),  # 10
    (2.172, 0.922, 1.713),
    (-1.586, 0.215, 1.564),
    (-3.06, 0.003, None),
    (1.675, 0.051, 1.788),
    (0.504, 0.227, None),  # 15
    (1.696, 0.379, 1.785),
    (-7.29, 0.056, None),
    (0.0, 0.052, 1.522),
    (0.0, 0.054, None),
    (-8.173, 0.184, 1.465),  # 20
    (-0.707, 0.112, None),
    (-1.383, 0.513, 1.785),
    (2.378, 0.072, None),
    (-2.685, 0.158, 1.465),
    (-0.835, 0.004, None),  # 25
    (22.61, 0.178, 1.465),
    (-1.303, 2.351, None),  # 27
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
