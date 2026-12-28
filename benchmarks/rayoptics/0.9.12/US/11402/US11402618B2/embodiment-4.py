"""US11402618B2/embodiment-4: microscope objective, 11 elements, 45 mm, NA 0.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 21.6

ROWS = [  # radius (0 is flat), thickness, index
    (17.2175, 4.0031, 1.49846),  # 1
    (76.6386, 0.3, None),
    (24.9437, 3.4662, 1.43986),
    (-85.3746, 0.7, 1.51825),
    (28.6539, 0.4, None),  # 5
    (19.3353, 3.4385, 1.43986),
    (-48.9812, 1.0902, 1.48915),
    (114.7877, 0.5, None),
    (9.8529, 3.4328, 1.43986),
    (-133.0254, 2.8398, 1.75844),  # 10
    (6.2208, 4.0752, None),
    (-7.3946, 0.5, 1.51825),
    (7.6703, 5.4593, 1.43986),
    (-11.5699, 4.1897, None),
    (17.9676, 2.6598, 1.51825),  # 15
    (-24.9359, 1.0, 1.88815),
    (-21.7946, 10.964, None),
    (0.0, 0.17, 1.52626),
    (0.0, 0.0, None),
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
