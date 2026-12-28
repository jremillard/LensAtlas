"""US5121255A/example-2: microscope objective, 3 elements, 30 mm, NA 0.083. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 4.9797

ROWS = [  # radius (0 is flat), thickness, index
    (10.06, 3.8, 1.454404),  # 1
    (-5.613, 0.16, None),
    (-5.4, 3.75, 1.488346),
    (44.71, 21.4, None),
    (13.83, 1.0, 1.488346),  # 5
    (44.3, 2.95555, None),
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
