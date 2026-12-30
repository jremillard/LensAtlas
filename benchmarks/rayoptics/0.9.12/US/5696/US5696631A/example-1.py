"""Unit magnification lithography lens for 248 nm, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 125.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-621.447, 6.8, 1.50832),  # 1
    (-123.233, 0.68, None),
    (142.712, 12.0, 1.50832),
    (-202.829, 8.37, None),
    (115.747, 8.49, 1.50832),  # 5
    (609.474, 0.5, None),
    (70.825, 9.66, 1.50832),
    (132.376, 31.158, None),
    (-3051.5, 12.0, 1.50832),
    (31.279, 4.565, None),  # 10
    (0.0, 4.565, None),
    (-31.279, 12.0, 1.50832),
    (3051.5, 31.158, None),
    (-132.376, 9.66, 1.50832),
    (-70.825, 0.5, None),  # 15
    (-609.474, 8.49, 1.50832),
    (-115.747, 8.37, None),
    (202.829, 12.0, 1.50832),
    (-142.712, 0.68, None),
    (123.233, 6.8, 1.50832),  # 20
    (621.447, 125.0, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
