"""Alignment microscope for an exposure machine, 27x, comparison example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 820.0  # nm
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it
DISTANCE = 97.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 63.35, 1.509926),  # 1
    (0.0, 50.0, None),
    (0.0, 5.0, 1.595359),
    (30.0015, 6.0, None),
    (37.6822, 6.0, 1.492247),  # 5
    (-77.6918, 213.0, None),
    (0.0, 14.9987, None),
    (0.0, 32.1309, None),
    (80.7154, 7.0, 1.509926),
    (50.6051, 5.0, None),  # 10
    (-65.4325, 6.0, 1.492247),
    (-41.2342, 5.0, None),
    (488.9258, 6.0, 1.595389),
    (0.0, 167.0314, None),
    (0.0, 168.6186, None),  # 15
    (0.0, 5.0, 1.509926),
    (0.0, 50.0, None),
    (0.0, 10.0, 1.509926),
    (0.0, 100.0, None),
    (0.0, 10.0, 1.509926),  # 20
    (0.0, 173.5, None),
    (0.0, 61.4669, None),
    (0.0, 24.1926, None),
    (65.5, 6.0, 1.760624),
    (-65.5, 1.0, None),  # 25
    (32.58, 4.0, 1.783239),
    (-47.79, 1.0, None),
    (-25.0, 5.0, 1.760624),
    (-107.5394, 50.2248, None),  # 29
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
