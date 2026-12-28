"""US5159492A/table-8: microscope objective, 6 elements, 150 mm, NA 0.01667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 4.9989

ROWS = [  # radius (0 is flat), thickness, index
    (6.9, 1.45, 1.454404),  # 1
    (-25.393, 0.1, None),
    (-15.91, 0.9, 1.488346),
    (10.11, 0.1, None),
    (6.643, 2.2, 1.454404),  # 5
    (-7.91, 0.68, None),
    (-6.07, 3.55, 1.488346),
    (22.167, 9.5, None),
    (-1.695, 0.9, 1.488346),
    (2.423, 10.15, None),  # 10
    (1244.835, 1.6, 1.454404),
    (-6.272, 13.73169, None),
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
