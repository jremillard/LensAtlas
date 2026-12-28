"""US5798870A/embodiment-1: microscope objective, 8 elements, 10 mm, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius (0 is flat), thickness, index
    (-11.5001, 2.1, 1.5014),  # 1
    (12.5, 3.45, 1.6034),
    (-27.893, 14.35, None),
    (213.923, 5.95, 1.4339),
    (-11.5001, 1.3, 1.6889),  # 5
    (-28.89, 0.9, None),
    (41.984, 1.5, 1.6034),
    (16.7003, 5.7, 1.4339),
    (-30.946, 0.85, None),
    (13.8449, 6.05, 1.4978),  # 10
    (299.947, 0.25, None),
    (9.3534, 9.8, 1.5638),
    (4.8011, 1.8, None),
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
