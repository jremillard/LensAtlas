"""US3592530A/table-9: microscope objective, 7 elements, 4.53 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 5.8869

ROWS = [  # radius (0 is flat), thickness, index
    (-11.47, 1.2, 1.62985),  # 1
    (-16.759, 0.3, None),
    (0.0, 1.5, 1.72311),
    (-40.328, 30.35, None),
    (9.5, 2.0, 1.57086),  # 5
    (-7.924, 0.9, 1.79192),
    (0.0, 1.5, None),
    (5.081, 2.12, 1.5201),
    (-18.793, 0.8, 1.79192),
    (51.111, 0.3, None),  # 10
    (2.922, 3.56, 1.72311),
    (2.45, 0.312, None),
    (0.0, 0.17, 1.52491),
    (0.0, 0.0, None),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
