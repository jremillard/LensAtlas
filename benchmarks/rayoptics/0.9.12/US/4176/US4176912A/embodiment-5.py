"""US4176912A/embodiment-5: microscope objective, 5 elements, 1 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.745, 0.1385, 1.6583),  # 1
    (-4.2025, 0.0057, None),
    (0.5122, 0.1313, 1.618),
    (2.0378, 0.0074, None),
    (0.0, 0.3397, 1.80518),  # 5
    (0.2015, 0.069, None),
    (-0.3415, 0.3135, 1.62041),
    (-0.4327, 0.0199, None),
    (0.4373, 0.0741, 1.6968),
    (-4.2976, 0.4277, None),  # 10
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
