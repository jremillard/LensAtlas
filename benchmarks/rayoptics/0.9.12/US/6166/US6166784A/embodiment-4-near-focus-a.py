"""Endoscope lens with switchable liquid crystal lenses, focused at 3.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.077  # no value depends on it
DISTANCE = 3.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.46, 1.88),  # 1
    (1.009, 0.83, None),
    (5.908, 2.12, 1.77),
    (-2.0, 0.1, None),
    (0.0, 0.0, None),  # 5
    (0.0, 0.3, 1.56),
    (0.0, 0.014, 1.76),
    (-16.304, 0.25, 1.56),
    (16.304, 0.014, 1.52),
    (0.0, 0.3, 1.56),  # 10
    (0.0, 0.03, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.03, None),
    (0.0, 0.62, 1.51),
    (0.0, 0.079, None),  # 15
    (5.772, 1.3, 1.7),
    (-1.273, 0.28, 1.85),
    (-5.02, 0.1, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.89, None),  # 20
    (0.0, 1.0, 1.52),
    (0.0, 1.25, 1.52),
    (0.0, 0.1177735, None),  # 23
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
