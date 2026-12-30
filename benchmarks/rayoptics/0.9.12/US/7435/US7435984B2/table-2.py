"""First part of an alignment microscope, 2x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 820.0  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 63.35, 1.509926),  # 1
    (0.0, 50.0, None),
    (243.76, 5.5, 1.731674),
    (-343.6939, 191.6043, None),
    (0.0, 38.3957, None),  # 5
    (0.0, 5.0, 1.731674),
    (-32.1509, 2.1, None),
    (-24.253, 3.0, 1.481913),
    (28.4, 3.3, None),
    (36.3941, 5.0, 1.731674),  # 10
    (-44.4537, 3.0, None),
    (-60.5452, 1.5, 1.72472),
    (63.36834, 4.5, None),
    (0.0, 5.0, 1.509926),
    (0.0, 3.0, None),  # 15
    (0.0, 10.0, 1.509926),
    (0.0, 0.0, None),
    (0.0, 330.04, None),  # 18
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
