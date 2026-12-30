"""Tele extender behind the lens, 9 elements, 2 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -49.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (136.414, 1.2, 1.83481),  # 1
    (22.175, 7.36, 1.59551),
    (-68.331, 9.43, None),
    (-58.764, 1.2, 1.7725),
    (18.051, 11.19, 1.62588),  # 5
    (-20.915, 1.2, 1.7725),
    (71.344, 0.58, None),
    (51.044, 7.75, 1.7495),
    (-27.171, 1.2, 1.8081),
    (90.127, 1.42, None),  # 10
    (150.04, 8.06, 1.65412),
    (-27.823, 0.15, None),
    (-71.798, 1.5, 1.7725),
    (1016.662, 52.75, None),  # 14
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
