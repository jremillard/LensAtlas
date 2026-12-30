"""Wide-angle lens, 17 elements, 25 mm, f/3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (50.2529, 8.7, 1.62),  # 1
    (92.0163, 0.05, None),
    (32.0126, 1.0, 1.874),
    (18.6988, 10.51, None),
    (54.5994, 1.5, 1.92286),  # 5
    (21.9437, 4.85, None),
    (62.7726, 1.5, 1.883),
    (23.1902, 5.38, None),
    (-176.8511, 4.15, 1.757),
    (35.9626, 1.92, None),  # 10
    (97.3607, 4.0, 1.92286),
    (-77.8342, 1.18, None),
    (0.0, 1.5, 1.52249),
    (0.0, 1.18, None),
    (42.2118, 17.87, 1.65016),  # 15
    (-23.54, 0.01, 1.57),
    (-23.53, 2.15, 1.92286),
    (-32.4246, 2.51, None),
    (0.0, 1.49, None),
    (78.278, 9.49, 1.883),  # 20
    (12.2789, 0.01, 1.57),
    (12.2811, 7.404, 1.6445),
    (-40.166, 0.5, None),
    (0.0, 2.56, None),
    (-45.2866, 4.5, 1.62),  # 25
    (-11.546, 0.01, 1.57),
    (-11.543, 0.74, 1.7185),
    (-29.6646, 0.06, None),
    (26.5153, 3.84, 1.65052),
    (-25.9265, 0.18, None),  # 30
    (-56.0023, 0.96, 1.874),
    (29.9968, 3.25, None),
    (-21.5144, 0.69, 1.883),
    (28.9861, 0.01, 1.57),
    (29.0109, 6.89, 1.497),  # 35
    (-18.0911, 0.25, None),
    (-95.1794, 3.0, 1.497),
    (-31.5296, 47.791, None),  # 38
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
out["bf"] = focus(lens)
print(json.dumps(out))
