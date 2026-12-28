"""US5739958A/embodiment-6: microscope objective, 12 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (6.0462, 2.5, 1.84666),  # 1
    (-9.3356, 0.9, 1.74),
    (4.24, 2.8617, None),
    (-3.1779, 5.5333, 1.7185),
    (6.1436, 7.3398, 1.497),  # 5
    (-5.9893, 0.2, None),
    (-28.3383, 1.1, 1.883),
    (8.8854, 3.5, 1.43875),
    (-11.9296, 1.509, None),
    (11.2549, 4.5, 1.43875),  # 10
    (-19.7586, 1.0, 1.52944),
    (25.3541, 2.5, 1.43875),
    (-91.1232, 1.7794, None),
    (10.548, 4.0, 1.43875),
    (-10.4219, 1.25, 1.6445),  # 15
    (-19.4183, 0.2, None),
    (5.3952, 2.0003, 1.883),
    (9.7625, 2.7, None),
    (0.0, 3.0, 1.52289),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
