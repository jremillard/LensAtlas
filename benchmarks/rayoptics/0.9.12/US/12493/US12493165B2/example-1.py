"""US12493165B2/example-1: microscope objective, 6 elements, 71.962 mm, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.5139

ROWS = [  # radius (0 is flat), thickness, index
    (11.9734, 3.033, 1.497),  # 1
    (-100.508, 0.25, None),
    (11.8529, 3.0, 1.43875),
    (-30.8327, 1.2, 1.755),
    (16.9117, 9.869, None),  # 5
    (-9.2794, 0.9, 1.755),
    (6.4679, 2.093, 1.43875),
    (-127.4825, 13.657, None),
    (28.8854, 2.578, 1.65412),
    (-28.8854, 12.539, None),  # 10
    (0.0, 0.00753, None),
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
out["fg1"] = float(build(ROWS[8:10]).fl_obj)
out["fg2"] = float(build(ROWS[2:8]).fl_obj)
out["fg3"] = float(build(ROWS[0:2]).fl_obj)
print(json.dumps(out))
