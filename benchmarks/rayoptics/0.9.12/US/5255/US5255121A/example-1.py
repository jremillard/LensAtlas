"""US5255121A/example-1: eyepiece, 7 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.12501

ROWS = [  # radius (0 is flat), thickness, index
    (97.2143, 3.0, 1.7552),  # 1
    (38.1555, 4.5, None),
    (-675.2436, 4.5, 1.7552),
    (-51.9734, 8.001, None),
    (0.0, 14.4967, None),  # 5
    (-68.3048, 3.5, 1.7552),
    (92.832, 3.8, None),
    (258.591, 6.7, 1.60311),
    (-34.6242, 0.2, None),
    (77.0584, 5.5, 1.697),  # 10
    (-90.5779, 0.15, None),
    (22.9329, 7.8, 1.6779),
    (-224.4094, 2.0, 1.84666),
    (39.6789, 19.26236, None),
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
