"""US4146304A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius (0 is flat), thickness, index
    (0.8206, 0.0361, 1.50378),  # 1
    (5.2782, 0.0035, None),
    (0.5126, 0.0829, 1.4925),
    (-0.5966, 0.0958, 1.60342),
    (0.9547, 0.3387, None),  # 5
    (1.472, 0.1292, 1.83481),
    (-0.7592, 0.1183, None),
    (-0.3113, 0.0351, 1.48749),
    (0.7588, 0.5115, None),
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
