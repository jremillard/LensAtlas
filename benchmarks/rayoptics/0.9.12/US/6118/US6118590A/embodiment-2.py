"""Endoscope objective, 4 elements, 0.9271 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3428, 1.883),  # 1
    (0.6603, 0.5764, None),
    (0.0, 0.4, 1.52287),
    (0.0, 0.2, None),
    (5.7, 0.7, 1.75512),  # 5
    (-1.35, 0.1123, None),
    (0.0, 0.4, 1.52287),
    (0.0, 0.2102, None),
    (3.1923, 0.2566, 1.84666),
    (1.1, 1.2, 1.5176),  # 10
    (-1.7357, 0.377, None),
    (0.0, 1.6, 1.5176),
    (0.0, 0.4, 1.52287),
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
out["focus"] = focus(lens)
print(json.dumps(out))
