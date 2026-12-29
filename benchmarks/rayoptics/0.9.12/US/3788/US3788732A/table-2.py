"""US3788732A/table-2: microscope eyepiece, 6 elements, 39.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.9824

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 18.6, None),  # 1: stop
    (-86.4, 4.0, 1.6014),
    (25.03, 10.107, 1.7335),
    (-25.03, 0.2, None),
    (25.03, 10.107, 1.7335),  # 5
    (-25.03, 4.0, 1.6014),
    (86.4, 3.074, None),
    (-17.0, 1.5, 1.74077),
    (28.715, 15.342, None),
    (-330.03, 8.0, 1.6968),  # 10
    (-26.47, -15.918, None),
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
print(json.dumps(out))
