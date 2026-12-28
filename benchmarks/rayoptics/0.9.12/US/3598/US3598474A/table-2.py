"""US3598474A/table-2: oil immersion microscope objective, 9 elements, 1.8277 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 4.5714

ROWS = [  # radius (0 is flat), thickness, index
    (-7.807, 1.807, 1.61328),  # 1
    (6.316, 2.134, 1.75496),
    (-57.458, 15.209, None),
    (24.331, 5.073, 1.48651),
    (-5.821, 1.165, 1.80491),  # 5
    (-25.988, 0.051, None),
    (8.142, 4.678, 1.48651),
    (-8.142, 1.225, 1.80491),
    (-15.997, 0.3, None),
    (6.179, 2.044, 1.78833),  # 10
    (11.187, 0.02, None),
    (2.788, 2.919, 1.96028),
    (1.6535, 0.58, 1.517),
    (0.0, 0.31, 1.515),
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
