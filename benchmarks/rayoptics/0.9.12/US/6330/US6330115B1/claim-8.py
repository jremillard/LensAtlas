"""US6330115B1/claim-8: eyepiece, 5 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 1.249

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 21.3813, None),  # 1: stop
    (197.204, 2.3, 1.812653),
    (36.763, 7.4, 1.776855),
    (-24.107, 0.25, None),
    (34.532, 3.7, 1.808207),  # 5
    (0.0, 2.7, None),
    (-30.176, 6.0, 1.812653),
    (-360.785, 33.7931, None),
    (31.101, 7.3, 1.812653),
    (34.196, -21.45996, None),  # 10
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
