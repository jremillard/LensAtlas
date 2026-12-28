"""US6853484B2/embodiment-12: microscope relay lens, 5 elements, 75.355 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.41964

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 19.51, None),  # 1
    (-17.412, 6.237, 1.6668),
    (68.007, 1.984, None),
    (186.835, 12.0, 1.497),
    (-27.475, 5.338, None),  # 5
    (-65.184, 8.384, 1.69895),
    (6455.163, 12.0, 1.71999),
    (-56.655, 2.554, None),
    (82.158, 12.0, 1.497),
    (-121.624, 159.616, None),  # 10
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
