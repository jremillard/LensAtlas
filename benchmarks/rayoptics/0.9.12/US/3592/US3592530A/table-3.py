"""US3592530A/table-3: microscope objective, 5 elements, 10.51 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 8.4077

ROWS = [  # radius (0 is flat), thickness, index
    (-10.938, 1.1, 1.7343),  # 1
    (-18.026, 1.0, None),
    (29.232, 2.0, 1.56606),
    (-29.232, 30.25, None),
    (9.84, 2.0, 1.60973),  # 5
    (-9.84, 1.0, 1.7686),
    (0.0, 0.4, None),
    (4.982, 7.0, 1.61022),
    (3.16, 0.794, None),
    (0.0, 0.17, 1.52491),  # 10
    (0.0, 0.0, None),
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
