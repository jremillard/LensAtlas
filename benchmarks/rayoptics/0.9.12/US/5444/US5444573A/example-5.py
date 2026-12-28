"""US5444573A/example-5: microscope objective, 10 elements, 4.5 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.1

ROWS = [  # radius (0 is flat), thickness, index
    (-7.0879, 1.25, 1.50378),  # 1
    (88.634, 3.3857, 1.59551),
    (-9.7733, 15.9097, None),
    (-130.8197, 3.0, 1.43389),
    (-6.4362, 1.1, 1.6134),  # 5
    (11.3027, 3.5, 1.43389),
    (-21.8132, 0.95, None),
    (10.5877, 4.78, 1.43389),
    (-11.6859, 1.2, 1.59551),
    (-20.4415, 0.3, None),  # 10
    (10.3121, 4.19, 1.43389),
    (-10.0636, 1.1, 1.6779),
    (-30.5735, 0.15, None),
    (3.5706, 4.8205, 1.6779),
    (2.2489, 0.51179, None),  # 15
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
