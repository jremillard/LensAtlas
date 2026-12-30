"""Re-imaging system between a photo lens and a television camera. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = -3.58  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1555.419, 5.5, 1.90265),  # 1
    (-103.087, 1.0, None),
    (41.84, 8.5, 1.90265),
    (432.93, 25.5, None),
    (93.787, 6.0, 1.86074),  # 5
    (-51.472, 1.5, None),
    (-30.505, 1.5, 1.5168),
    (13.863, 10.0, None),
    (-14.181, 1.5, 1.72825),
    (93.203, 7.0, 1.79668),  # 10
    (-18.807, 1.5, None),
    (0.0, 79.0, 1.90265),
    (0.0, 31.1, None),
    (169.708, 2.5, 1.61266),
    (108.088, 5.0, 1.49782),  # 15
    (-46.362, 0.7, None),
    (53.378, 5.0, 1.59319),
    (-44.517, 2.0, 1.84042),
    (-272.067, 13.64, None),
    (0.0, 1.5, 1.5444),  # 20
    (0.0, 7.0, 1.5168),
    (0.0, 50.5, 1.6968),
    (0.0, 10.0, 1.5168),
    (0.0, 10.23, None),  # 24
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
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
