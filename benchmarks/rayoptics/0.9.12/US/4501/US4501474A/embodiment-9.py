"""US4501474A/embodiment-9: microscope objective, 8 elements, 0.837 mm, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.11718

ROWS = [  # radius (0 is flat), thickness, index
    (0.1211, 0.063, 1.497),  # 1
    (-0.1116, 0.014, 1.50048),
    (2.1564, 0.0023, None),
    (0.0943, 0.0116, 1.74),
    (0.0524, 0.0453, 1.497),  # 5
    (0.0834, 0.0211, None),
    (-0.0862, 0.0116, 1.60311),
    (0.0561, 0.0479, 1.5927),
    (-0.1454, 0.0571, None),
    (0.1877, 0.012, 1.6968),  # 10
    (0.0783, 0.1791, None),
    (-0.4311, 0.0327, 1.755),
    (-0.1438, 0.06008, None),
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
