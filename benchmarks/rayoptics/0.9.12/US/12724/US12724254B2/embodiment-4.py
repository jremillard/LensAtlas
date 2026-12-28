"""US12724254B2/embodiment-4: microscope objective, 5 elements, 141.09 mm, NA 0.06366. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 17.9631

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (18.644, 9.253, 1.4378),
    (-28.145, 0.843, None),
    (-26.335, 6.59, 1.7292),
    (-133.706, 10.642, None),  # 5
    (-40.125, 1.0, 1.6477),
    (-26.808, 6.595, None),
    (-13.68, 10.0, 1.7725),
    (-56.002, 40.0, None),
    (90.69, 10.0, 1.7433),  # 10
    (-452.08, 25.789, None),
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
