"""US12493165B2/example-2: microscope objective, 6 elements, 80 mm, NA 0.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.6

ROWS = [  # radius (0 is flat), thickness, index
    (15.4841, 2.087, 1.497),  # 1
    (-83.5544, 0.25, None),
    (15.4462, 3.0, 1.43875),
    (-37.7249, 1.2, 1.755),
    (22.6363, 17.12, None),  # 5
    (-10.1833, 0.9, 1.7725),
    (7.4434, 1.792, 1.43875),
    (77.8135, 10.02, None),
    (25.1944, 3.042, 1.65412),
    (-25.1944, 11.609, None),  # 10
    (0.0, 0.00247, None),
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
