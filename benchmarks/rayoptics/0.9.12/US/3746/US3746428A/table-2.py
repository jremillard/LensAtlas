"""US3746428A/table-2: oil immersion microscope objective, 13 elements, 1.8277 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 4.7517

ROWS = [  # radius (0 is flat), thickness, index
    (32.935, 1.955, 1.78446),  # 1
    (-6.21, 2.088, 1.78833),
    (8.13, 9.237, None),
    (9.492, 2.0, 1.68049),
    (7.135, 3.18, 1.43381),  # 5
    (-14.55, 0.026, None),
    (-46.906, 1.0, 1.68049),
    (6.356, 3.031, 1.43381),
    (-57.211, 0.311, None),
    (11.897, 3.675, 1.43381),  # 10
    (-5.01, 1.0, 1.68049),
    (735.132, 0.031, None),
    (13.178, 3.561, 1.43381),
    (-5.277, 1.0, 1.64316),
    (-7.25, 0.3, None),  # 15
    (6.077, 1.95, 1.78833),
    (11.688, 0.02, None),
    (2.606, 2.944, 1.80264),
    (1.653, 0.53, 1.517),
    (0.0, 0.32, 1.515),  # 20
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
print(json.dumps(out))
