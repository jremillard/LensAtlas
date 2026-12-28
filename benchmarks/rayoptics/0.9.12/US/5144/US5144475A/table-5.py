"""US5144475A/table-5: microscope objective, 5 elements, 15 mm, NA 0.16667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 4.9993

ROWS = [  # radius (0 is flat), thickness, index
    (8.885, 5.0, 1.454404),  # 1
    (-9.823, 1.0, None),
    (-6.91, 3.7, 1.488346),
    (3.825, 0.1, None),
    (3.392, 5.0, 1.454404),  # 5
    (-3.333, 0.1, None),
    (-2.988, 4.4, 1.488346),
    (-9.955, 0.1, None),
    (4.475, 4.25, 1.454404),
    (2.578, 2.00205, None),  # 10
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
