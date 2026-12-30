"""Telecentric rear converter 4x for a video lens f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = -19.82967  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 1.0, 1.713),  # 1
    (11.74, 3.5, 1.595),
    (-28.926, 1.0, None),
    (-21.533, 1.0, 1.796),
    (8.784, 12.312, None),  # 5
    (43.024, 1.0, 1.805),
    (22.856, 2.5, None),
    (72.604, 5.0, 1.516),
    (-12.466, 1.323, None),
    (20.0, 1.0, 1.713),  # 10
    (11.74, 3.5, 1.595),
    (-28.926, 1.0, None),
    (-21.533, 1.0, 1.796),
    (8.784, 12.312, None),
    (43.024, 1.0, 1.805),  # 15
    (22.856, 2.5, None),
    (72.604, 5.0, 1.516),
    (-12.466, 20.99649, None),  # 18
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
print(json.dumps(out))
