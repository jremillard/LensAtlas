"""US11016281B2/table-1: microscope system, 12 elements, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 12.56
OBJECT_DISTANCE = 156.927

ROWS = [  # radius (0 is flat), thickness, index
    (-40.6619, 3.03, 1.64825),  # 1
    (50.71, 6.024, 1.83932),
    (-84.3099, 0.697, None),
    (102.8477, 3.474, 1.81077),
    (37.5679, 7.732, 1.48915),  # 5
    (-68.7541, 119.0, None),
    (14.0427, 3.57, 1.49846),
    (-185.9612, 0.301, None),
    (18.1858, 3.897, 1.43986),
    (-20.4365, 1.561, 1.48915),  # 10
    (20.1257, 0.471, None),
    (8.5226, 2.977, 1.43986),
    (-36.266, 2.523, 1.75844),
    (5.7177, 2.746, None),
    (-7.3477, 1.733, 1.51825),  # 15
    (10.1728, 3.09, 1.43986),
    (-9.8755, 8.021, None),
    (22.1977, 3.268, 1.51825),
    (-20.4097, 13.244, None),
    (0.0, 0.17, 1.52626),  # 20
    (0.0, 0.01322, None),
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(float(lens.m))
print(json.dumps(out))
