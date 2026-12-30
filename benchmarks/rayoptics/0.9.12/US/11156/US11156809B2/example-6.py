"""Lens for one eye of a stereo endoscope, 9 elements, 2.012 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.1  # no value depends on it
DISTANCE = 94.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.59, 1.8061),  # 1
    (2.356, 0.82, None),
    (7.156, 0.47, 1.72916),
    (3.03, 0.53, None),
    (20.454, 0.86, 1.883),  # 5
    (-7.742, 0.12, None),
    (5.188, 0.76, 1.883),
    (14.724, 0.41, None),
    (0.0, 0.53, None),
    (-6.22, 0.82, 1.883),  # 10
    (-5.026, 0.12, None),
    (-42.83, 0.82, 1.883),
    (-4.84, 0.12, None),
    (6.109, 1.59, 1.58913),
    (-2.461, 0.41, 1.92286),  # 15
    (-16.886, 1.31, None),
    (11.356, 0.65, 1.883),
    (0.0, 0.52, None),
    (0.0, 0.59, 1.51633),
    (0.0, 0.02, 1.51),  # 20
    (0.0, 0.47, 1.51009),
    (0.0, 0.0, None),  # 22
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
out["image"] = focus(lens)
print(json.dumps(out))
