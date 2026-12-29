"""US9664886B2/table-9: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 25.2

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.2, None),  # 1
    (108.373, 44.1565, 1.497),
    (-420.1585, 17.4045, None),
    (37.7218, 16.3353, 1.497),
    (-147.0718, 7.2894, 1.51633),  # 5
    (26.8628, 24.5481, None),
    (-39.8089, 12.9467, 1.72047),
    (77.0609, 27.5053, 1.43875),
    (-71.3383, 1.0, None),
    (196.7487, 10.569, 1.6968),  # 10
    (-109.7848, 8.7513, None),
    (-700.0, 43.5824, 1.85026),
    (-152.7466, 54.887315, None),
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
