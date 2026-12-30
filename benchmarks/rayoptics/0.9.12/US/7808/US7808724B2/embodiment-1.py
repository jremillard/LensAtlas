"""Telecentric camera lens for fluorescence, magnification 0.5, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 488.0  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 265.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 11.315, 1.75057),  # 1
    (-195.54, 15.0, None),
    (0.0, 4.0, 1.46301),
    (0.0, 15.0, None),
    (113.28, 17.089, 1.64996),  # 5
    (-113.28, 9.0, 1.80596),
    (0.0, 167.186, None),
    (21.3, 12.179, 1.81834),
    (0.0, 3.5, 1.87144),
    (18.37, 6.5, None),  # 10
    (0.0, 0.76, 1.52978),
    (0.0, 0.94, None),  # 12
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
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
