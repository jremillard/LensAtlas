"""Endoscope objective, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.029  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.9998, 0.25, 1.883),  # 1
    (0.5556, 0.44, None),
    (8.4585, 0.75, 1.72825),
    (-0.6565, 0.25, 1.883),
    (5.6421, 0.04, None),  # 5
    (0.0, 0.0, None),
    (3.0775, 0.73, 1.51633),
    (-0.9789, 0.12, None),
    (2.439, 0.76, 1.62041),
    (-0.7143, 0.27, 2.10205),  # 10
    (-1.1813, 0.37, None),
    (0.0, 2.0, 1.5592),
    (0.0, 0.15, 1.51633),
    (0.0, 0.0, None),  # 14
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
