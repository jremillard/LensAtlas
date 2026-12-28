"""US4624535A/embodiment-5: microscope objective, 7 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-0.768, 0.218, 1.6727),  # 1
    (11.121, 0.537, 1.51633),
    (-1.238, 0.41, None),
    (3.048, 0.345, 1.62364),
    (-2.328, 0.555, None),  # 5
    (2.365, 0.433, 1.497),
    (-1.108, 0.248, 1.7847),
    (25.552, 0.019, None),
    (0.84, 0.376, 1.60311),
    (4.383, 0.062, None),  # 10
    (0.379, 0.177, 1.60311),
    (0.245, 0.501, None),
    (0.0, 0.021, 1.523),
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
