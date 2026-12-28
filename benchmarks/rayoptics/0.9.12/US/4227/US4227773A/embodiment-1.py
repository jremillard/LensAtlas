"""US4227773A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.32

ROWS = [  # radius (0 is flat), thickness, index
    (0.4933, 0.0853, 1.4925),  # 1
    (4.869, 0.0044, None),
    (0.314, 0.0721, 1.63854),
    (1.3149, 0.1579, 1.43389),
    (20.3323, 0.0223, 1.72825),  # 5
    (0.1602, 0.144, None),
    (-0.1584, 0.0235, 1.53256),
    (3.7731, 0.1278, 1.65844),
    (-0.2743, 0.0044, None),
    (1.1061, 0.0814, 1.4925),  # 10
    (-0.4823, 0.7141, None),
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
