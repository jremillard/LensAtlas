"""Camera lens, 18 elements, 5.1 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (65.431, 2.0, 1.88299),  # 1
    (28.335, 10.19, None),
    (84.69, 1.9, 1.816),
    (35.834, 8.69, None),
    (-354.748, 1.8, 1.816),  # 5
    (83.241, 2.2, None),
    (110.758, 10.77, 1.68893),
    (-45.664, 1.75, None),
    (246.532, 20.21, 1.45),
    (-37.692, 0.12, None),  # 10
    (1542.514, 1.7, 1.86645),
    (21.522, 3.58, None),
    (59.891, 12.01, 1.75942),
    (-92.732, 2.0, 1.63614),
    (24.463, 25.84, None),  # 15
    (97.604, 11.28, 1.72915),
    (16.858, 5.88, 1.5927),
    (-186.354, 5.4, None),
    (0.0, 4.0, None),
    (0.0, 4.0, 1.59551),  # 20
    (-23.664, 2.0, 1.58913),
    (0.0, 11.65, None),
    (53.344, 7.17, 1.48749),
    (-36.579, 1.0, None),
    (-76.885, 2.0, 1.88299),  # 25
    (33.714, 8.0, 1.497),
    (-48.224, 1.0, None),
    (92.851, 2.0, 1.88299),
    (28.806, 7.0, 1.497),
    (-74.97, 0.12, None),  # 30
    (31.041, 7.5, 1.48749),
    (-93.158, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 9.62, None),  # 35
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[31:-1])
print(json.dumps(out))
