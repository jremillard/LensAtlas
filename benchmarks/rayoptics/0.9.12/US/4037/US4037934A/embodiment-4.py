"""US4037934A/embodiment-4: microscope objective, 8 elements, 1 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius (0 is flat), thickness, index
    (-45.024, 0.263, 1.487),  # 1
    (3.255, 0.956, 1.434),
    (-1.143, 0.263, 1.618),
    (-9.768, 0.359, None),
    (3.59, 0.478, 1.618),  # 5
    (-8.052, 0.048, None),
    (1.553, 0.837, 1.487),
    (-2.17, 0.239, 1.689),
    (7.246, 0.179, None),
    (1.113, 0.394, 1.434),  # 10
    (4.929, 0.019, None),
    (0.704, 0.598, 1.774),
    (0.911, 0.129, None),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
