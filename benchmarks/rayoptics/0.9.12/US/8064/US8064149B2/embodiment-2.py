"""Fisheye lens for day and night, 8 elements, 190 degrees, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.078  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (29.794, 3.801, 1.7724),  # 1
    (7.112, 3.12, None),
    (37.956, 3.089, 1.7724),
    (3.798, 4.071, None),
    (-13.824, 2.725, 1.7616),  # 5
    (-3.99, 0.911, 1.6967),
    (-9.399, 4.205, None),
    (0.0, 0.2, None),
    (5.358, 2.011, 1.5687),
    (-4.515, 0.39, None),  # 10
    (-3.527, 0.842, 1.8049),
    (7.737, 0.169, None),
    (15.055, 1.731, 1.6203),
    (-4.573, 0.2, None),
    (8.965, 1.539, 1.6399),  # 15
    (-20.109, 1.986, None),
    (0.0, 3.0, 1.5167),
    (0.0, 1.0, None),  # 18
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
