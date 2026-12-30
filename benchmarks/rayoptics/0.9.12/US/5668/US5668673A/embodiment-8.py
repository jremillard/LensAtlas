"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 196.018  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-5157.341, 35.0, 1.508385),  # 1
    (-342.424, 264.35, None),
    (418.888, 35.0, 1.508385),
    (-2971.961, 0.1, None),
    (479.951, 35.0, 1.508385),  # 5
    (219.08, 314.8, None),
    (-194.621, 18.0, 1.508385),
    (-370.491, 159.4, None),
    (-586.251, -159.4, "mirror"),
    (-370.491, -18.0, 1.508385),  # 10
    (-194.621, -187.6, None),
    (-275.679, -35.5, 1.508385),
    (507.601, -112.35, None),
    (144.909, -6.5, 1.508385),
    (-700.764, -35.7, None),  # 15
    (198.506, -35.0, 1.508385),
    (137.057, -793.6, None),
    (934.699, 697.1, "mirror"),
    (167.048, 23.8, 1.467877),
    (-305.25, 3.25, None),  # 20
    (-269.515, 6.5, 1.508385),
    (1602.279, 0.1, None),
    (83.085, 35.0, 1.467871),
    (534.963, 8.0, None),
    (-2442.622, 28.5, 1.508385),  # 25
    (51.803, 1.35, None),
    (52.498, 23.6, 1.467877),
    (895.515, 0.1, None),
    (159.859, 23.4, 1.467877),
    (1657.174, 0.1, None),  # 30
    (216.018, 7.5, 1.508385),
    (434.319, 15.0, None),  # 32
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
