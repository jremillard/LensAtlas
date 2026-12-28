"""US6226119B1/table-1: stereo microscope objective, 12 elements, 36 mm, NA 0.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20.16

ROWS = [  # radius (0 is flat), thickness, index
    (87.04, 6.8, 1.48479),  # 1
    (-248.625, 4.3, None),
    (-51.848, 5.5, 1.6445),
    (33.156, 21.3, 1.65016),
    (-59.222, 2.1, None),  # 5
    (110.616, 11.3, 1.497),
    (-55.905, 5.5, 1.6445),
    (55.905, 1.1, None),
    (65.473, 9.8, 1.6228),
    (-137.71, 2.0, None),  # 10
    (85.233, 9.9, 1.72342),
    (-32.302, 4.0, 1.755),
    (6321.393, 2.7, None),
    (-64.339, 3.4, 1.7185),
    (43.481, 22.3, 1.497),  # 15
    (-39.243, 0.13, None),
    (15.96, 8.627, 1.497),
    (-35.527, 2.198, 1.79952),
    (-133.821, 1.5, None),
    (0.0, 4.0, 1.52287),  # 20
    (0.0, 6.51666, None),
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
