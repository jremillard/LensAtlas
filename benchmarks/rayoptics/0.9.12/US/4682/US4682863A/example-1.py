"""Micrographic lens, 10 elements, 40.4 mm, f/5.6, 1/30. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 1197.054  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (71.913, 11.63, 1.48749),  # 1
    (38.199, 11.37, None),
    (40.073, 8.58, 1.48749),
    (24.243, 34.29, None),
    (26.899, 9.68, 1.726),  # 5
    (-28.461, 3.97, 1.70154),
    (83.38, 1.43, None),
    (83.38, 5.55, 1.713),
    (-64.61, 0.87, None),
    (0.0, 0.96, None),  # 10
    (-33.828, 1.58, 1.51454),
    (0.0, 0.25, None),
    (-441.682, 5.96, 1.56384),
    (-9.403, 5.73, 1.66446),
    (-26.506, 14.03, None),  # 15
    (-17.896, 3.5, 1.53172),
    (101.558, 5.52, 1.60342),
    (-59.392, 12.21, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
