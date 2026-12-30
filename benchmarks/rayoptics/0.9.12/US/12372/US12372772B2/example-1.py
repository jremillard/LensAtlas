"""Endoscope objective, 6 elements, 0.892 mm, f/8.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.045  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, 1.88299),  # 1
    (1.1757, 0.58, None),
    (0.0, 0.35, 2.001),
    (0.0, 0.035, None),
    (0.0, 0.33, 1.91082),  # 5
    (0.8922, 1.23, 1.69895),
    (-1.6608, 0.645, None),
    (0.0, 0.035, None),
    (0.0, 0.89, 1.43875),
    (-1.2133, 0.1, None),  # 10
    (-3.8959, 0.63, 1.83481),
    (-0.7768, 0.35, 2.00069),
    (-1.9004, 0.4003, None),
    (0.0, 1.25, 1.55919),
    (0.0, 1.25, 1.55919),  # 15
    (0.0, 0.4, 1.47144),
    (0.0, 0.0181, None),  # 17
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
