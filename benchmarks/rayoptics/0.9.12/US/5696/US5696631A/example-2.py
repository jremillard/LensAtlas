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
    (-607.544, 6.0, 1.50832),  # 1
    (-122.166, 0.5, None),
    (359.37, 11.752, 1.50832),
    (-267.589, 3.4, None),
    (105.008, 14.0, 1.50832),  # 5
    (-351.306, 0.5, None),
    (73.423, 6.469, 1.50832),
    (147.734, 35.243, None),
    (-532.703, 13.874, 1.50832),
    (32.569, 4.5, None),  # 10
    (0.0, 4.5, None),
    (-32.569, 13.874, 1.50832),
    (532.703, 35.243, None),
    (-147.734, 6.469, 1.50832),
    (-73.423, 0.5, None),  # 15
    (351.306, 14.0, 1.50832),
    (-105.008, 3.4, None),
    (267.589, 11.752, 1.50832),
    (-359.37, 0.5, None),
    (122.166, 6.0, 1.50832),  # 20
    (607.544, 125.0, None),  # 21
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
