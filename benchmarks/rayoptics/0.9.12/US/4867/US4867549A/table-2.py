"""Re-imaging system between a photo lens and a television camera. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.9  # no value depends on it
DISTANCE = -2.08  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-1661.828, 5.4, 1.90265),  # 1
    (-64.69, 0.1, None),
    (44.991, 5.8, 1.90265),
    (158.416, 46.342, None),
    (-265.897, 1.0, 1.51118),  # 5
    (15.822, 3.5, None),
    (-40.8, 1.0, 1.51118),
    (24.101, 3.0, 1.90265),
    (-93.381, 0.996, None),
    (0.0, 76.62, 1.56883),  # 10
    (0.0, 23.0, None),
    (107.999, 1.7, 1.86074),
    (29.543, 5.2, 1.67025),
    (-100.572, 3.67, None),
    (70.377, 3.0, 1.90265),  # 15
    (-138.283, 3.228, None),
    (0.0, 6.5, 1.5168),
    (0.0, 1.5, 1.5444),
    (0.0, 33.0, 1.60342),
    (0.0, 4.0, 1.50657),  # 20
    (0.0, 21.486, None),  # 21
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
