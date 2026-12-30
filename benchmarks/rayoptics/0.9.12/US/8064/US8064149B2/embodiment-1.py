"""Fisheye lens for day and night, 7 elements, 190 degrees, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.076  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (36.793, 6.806, 1.8346),  # 1
    (5.801, 3.26, None),
    (-52.565, 1.196, 1.8346),
    (5.511, 3.743, None),
    (-151.239, 6.159, 1.7845),  # 5
    (-9.068, 6.657, None),
    (0.0, 0.2, None),
    (6.509, 1.387, 1.5813),
    (-4.943, 0.185, None),
    (-3.771, 0.987, 1.8049),  # 10
    (7.223, 0.193, None),
    (15.973, 1.686, 1.6179),
    (-3.94, 0.197, None),
    (12.913, 1.368, 1.6179),
    (-17.252, 1.981, None),  # 15
    (0.0, 3.0, 1.5167),
    (0.0, 1.0, None),  # 17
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
