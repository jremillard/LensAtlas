"""Arthroscope objective of plastic lenses with a tilting prism. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.06  # no value depends on it
DISTANCE = 5.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.7, 1.59),  # 1
    (0.8, 0.7, None),
    (-1.1, 1.0, 1.59),
    (0.0, 1.4, 1.59),
    (0.0, 1.4, 1.59),  # 5
    (0.0, 0.2, None),
    (19.763, 1.0, 1.59),
    (1.5, 1.9, 1.492),
    (-2.062, 0.3, None),
    (4.132, 2.5, 1.492),  # 10
    (-1.5, 1.0, 1.59),
    (4.0, 1.4, 1.492),
    (2.304, 0.6, None),
    (2.391, 2.0, 1.492),
    (-4.3, 1.5, 1.59),  # 15
    (-11.5, 4.8, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
