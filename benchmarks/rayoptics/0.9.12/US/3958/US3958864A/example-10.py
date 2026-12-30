"""Camera lens, 10 elements, 1 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.8, 0.06825, 1.713),  # 1
    (1.47, 0.052, None),
    (1.8, 0.0648, 1.62),
    (0.8, 0.402, None),
    (-2.7735, 0.5646, 1.639),  # 5
    (-1.6863, 0.0036, None),
    (0.8416, 0.06477, 1.744),
    (0.6246, 0.31046, None),
    (0.9279, 0.31654, 1.744),
    (-0.6246, 0.112, 1.67),  # 10
    (1.8, 0.1095, None),
    (3.1404, 0.1855, 1.702),
    (-1.8, 0.1255, None),
    (-0.8416, 0.06488, 1.848),
    (1.8, 0.062, None),  # 15
    (-2.7735, 0.1065, 1.713),
    (-0.8473, 0.0266, None),
    (0.0, 0.16136, 1.788),
    (-1.16581, 1.2591, None),  # 19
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
