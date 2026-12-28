"""US12372768B2/objective-1: microscope objective, 11 elements, 8.9968 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 10.7962

ROWS = [  # radius (0 is flat), thickness, index
    (10.2299, 3.5697, 1.81643),  # 1
    (282.4159, 1.2, 1.7434),
    (6.5289, 4.7868, None),
    (-6.3158, 1.5, 1.67717),
    (33.7076, 4.971, 1.62033),  # 5
    (-9.5094, 0.2664, None),
    (34.4567, 4.9999, 1.43986),
    (-11.0585, 1.2, 1.62409),
    (93.0246, 0.3, None),
    (22.4173, 3.2787, 1.57098),  # 10
    (-43.0506, 0.7449, None),
    (54.4275, 1.2, 1.61664),
    (11.2089, 4.8718, 1.43986),
    (-90.9109, 0.9526, None),
    (17.5195, 2.5576, 1.75844),  # 15
    (534.4304, 0.3, None),
    (12.4513, 9.0, 1.88815),
    (10.6173, 3.6004, None),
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
out["fg1"] = float(build(ROWS[14:18]).fl_obj)
out["fg2"] = float(build(ROWS[11:14]).fl_obj)
out["fg3"] = float(build(ROWS[9:11]).fl_obj)
out["fg4"] = float(build(ROWS[6:9]).fl_obj)
out["fg5"] = float(build(ROWS[3:6]).fl_obj)
out["fg6"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
