"""US3925910A/example-1: microscope objective, 8 elements, 11.51 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.208

ROWS = [  # radius (0 is flat), thickness, index
    (11.782, 1.7, 1.6968),  # 1
    (88.716, 0.16, None),
    (6.629, 4.2, 1.48656),
    (63.654, 1.62, 1.64769),
    (3.127, 3.02, None),  # 5
    (-3.982, 3.03, 1.62588),
    (11.03, 3.44, 1.618),
    (-6.923, 0.28, None),
    (14.127, 2.14, 1.48656),
    (-7.304, 1.09, 1.6398),  # 10
    (-15.0, 0.11, None),
    (6.007, 1.93, 1.788),
    (16.437, 5.0, None),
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
