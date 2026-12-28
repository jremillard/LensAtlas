"""US4322136A/example-3: microscope objective, 7 elements, 1 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.6

ROWS = [  # radius (0 is flat), thickness, index
    (0.647, 0.171, 1.67),  # 1
    (-7.92, 0.011, None),
    (0.388, 0.176, 1.497),
    (-2.365, 0.129, 1.719),
    (0.204, 0.125, None),  # 5
    (-0.278, 0.316, 1.74),
    (2.101, 0.152, 1.497),
    (-0.503, 0.011, None),
    (1.361, 0.096, 1.497),
    (-0.857, 0.011, None),  # 10
    (0.615, 0.203, 1.723),
    (3.864, 0.36611, None),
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
