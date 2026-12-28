"""US4322136A/example-5: microscope objective, 8 elements, 1 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius (0 is flat), thickness, index
    (0.616, 0.135, 1.729),  # 1
    (7.687, 0.011, None),
    (0.421, 0.181, 1.487),
    (-2.66, 0.093, 1.676),
    (0.227, 0.25, None),  # 5
    (-0.287, 0.277, 1.74),
    (2.398, 0.257, 1.434),
    (-0.484, 0.011, None),
    (1.552, 0.15, 1.497),
    (-0.884, 0.011, None),  # 10
    (0.827, 0.129, 1.487),
    (3.4, 0.011, None),
    (0.601, 0.152, 1.834),
    (0.871, 0.34296, None),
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
