"""US11402618B2/embodiment-2: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.6097, 2.9823, 1.49846),  # 1
    (200.8748, 0.2014, None),
    (21.792, 3.5088, 1.53947),
    (-23.1614, 1.2008, 1.48915),
    (23.0739, 0.8301, None),  # 5
    (8.8717, 2.643, 1.43985),
    (-20.7121, 2.5618, 1.65141),
    (5.7921, 1.8251, None),
    (-9.4125, 1.3352, 1.69979),
    (23.1155, 3.2518, 1.49846),  # 10
    (-10.4868, 9.5453, None),
    (13.5456, 3.6835, 1.50738),
    (0.0, 13.8354, None),
    (0.0, 0.17, 1.52626),
    (0.0, 0.00345, None),  # 15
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
out["fg1"] = float(build(ROWS[8:12]).fl_obj)
out["fg2"] = float(build(ROWS[0:8]).fl_obj)
print(json.dumps(out))
