"""US6330115B1/claim-7: eyepiece, 6 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 1.2521

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 20.6265, None),  # 1: stop
    (-42.839, 2.8, 1.812653),
    (557.68, 6.6, 1.622872),
    (-24.107, 0.2, None),
    (51.491, 7.0, 1.776855),  # 5
    (-51.491, 0.2, None),
    (31.483, 4.66, 1.808207),
    (87.877, 3.34, None),
    (-50.681, 2.0, 1.812653),
    (50.681, 33.8364, None),  # 10
    (31.101, 7.3, 1.812653),
    (34.196, -21.45995, None),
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
