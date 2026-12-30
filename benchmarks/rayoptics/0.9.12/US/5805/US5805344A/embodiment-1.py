"""Lithography lens for 248 nm, NA 0.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 107.954  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-617.88, 30.375, 1.5084),  # 1
    (-207.0893, 0.934, None),
    (201.9739, 68.636, 1.5084),
    (-416.6217, 0.865, None),
    (460.0439, 7.061, 1.5084),  # 5
    (179.6999, 15.608, None),
    (-373.0162, 6.952, 1.5084),
    (249.496, 30.983, None),
    (-2591.2236, 11.541, 1.5084),
    (229.2357, 33.165, None),  # 10
    (-82.3025, 11.524, 1.5084),
    (569.8191, 9.159, None),
    (5523.6251, 36.703, 1.5084),
    (-156.82, 0.889, None),
    (610.3354, 41.168, 1.5084),  # 15
    (-221.8862, 0.883, None),
    (528.5938, 26.903, 1.5084),
    (-570.2004, 0.883, None),
    (423.5775, 21.883, 1.5084),
    (-1396.2999, 0.883, None),  # 20
    (203.9075, 22.715, 1.5084),
    (835.4548, 67.972, None),
    (-735.899, 8.386, 1.5084),
    (104.6386, 23.616, None),
    (-184.6683, 11.034, 1.5084),  # 25
    (288.7053, 58.171, None),
    (-74.5663, 11.343, 1.5084),
    (2318.9745, 11.371, None),
    (-283.4504, 22.211, 1.5084),
    (-142.5176, 1.323, None),  # 30
    (-5670.469, 39.484, 1.5084),
    (-146.6908, 0.883, None),
    (654.7531, 37.168, 1.5084),
    (-347.7071, 0.883, None),
    (254.9142, 31.6, 1.5084),  # 35
    (2133.198, 0.883, None),
    (164.8042, 27.885, 1.5084),
    (349.3775, 0.884, None),
    (108.9816, 73.045, 1.5084),
    (75.6698, 54.069, None),  # 40
    (46.2841, 16.956, 1.5084),
    (99.3161, 13.169, None),  # 42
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
