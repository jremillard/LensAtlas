"""US4624535A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-0.726, 0.618, 1.6968),  # 1
    (-12.571, 0.429, 1.697),
    (-1.328, 1.012, None),
    (-10.464, 0.531, 1.48749),
    (-1.658, 0.058, None),  # 5
    (3.38, 0.515, 1.497),
    (-1.282, 0.322, 1.80518),
    (359.613, 0.509, None),
    (1.378, 0.392, 1.5927),
    (-37.389, 0.142, None),  # 10
    (0.998, 0.667, 1.61405),
    (0.569, 0.521, None),
    (0.0, 0.022, 1.523),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
