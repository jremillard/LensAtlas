"""Objective of a disposable endoscope, seven plastic lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.19  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.493795),  # 1
    (3.1554, 6.463, None),
    (499.44, 0.787, 1.59501),
    (20.0274, 0.127, None),
    (18.7848, 2.54, 1.493795),  # 5
    (-6.5809, 0.127, None),
    (9.3673, 2.54, 1.493795),
    (-4.3228, 0.127, None),
    (-4.1407, 0.787, 1.590081),
    (-17.0259, 0.254, None),  # 10
    (17.0259, 0.787, 1.590081),
    (4.1407, 0.127, None),
    (4.3228, 2.54, 1.493795),
    (-9.3673, 6.129, None),  # 14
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
