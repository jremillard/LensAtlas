"""US4176912A/embodiment-6: microscope objective, 5 elements, 1 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.8754, 0.12, 1.64),  # 1
    (-2.8964, 0.0057, None),
    (0.5049, 0.1686, 1.618),
    (2.1046, 0.008, None),
    (0.0, 0.3177, 1.80518),  # 5
    (0.21, 0.0692, None),
    (-0.3659, 0.3143, 1.62041),
    (-0.4857, 0.0194, None),
    (0.5075, 0.0743, 1.72916),
    (-1.7376, 0.4275, None),  # 10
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
