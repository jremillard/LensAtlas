"""Relay lens and phone camera lens of a smartphone microscope. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.53  # no value depends on it
DISTANCE = 5.89  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (22.298, 5.0, 1.51633),  # 1
    (-6.717, 2.0, 1.84666),
    (-11.402, 0.2, None),
    (9.785, 3.0, 1.51633),
    (0.0, 3.0, None),  # 5
    (0.0, 0.5, 1.52308),
    (0.0, 0.0, None),
    (3.565, 1.2, 1.62041),
    (-17.768, 1.0, None),
    (-2.186, 0.6, 1.62004),  # 10
    (4.617, 0.8, None),
    (-65.01, 1.5, 1.62041),
    (-2.456, 6.6, None),  # 13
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
