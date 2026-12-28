"""US4501474A/embodiment-3: microscope objective, 8 elements, 0.878 mm, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius (0 is flat), thickness, index
    (0.2471, 0.0366, 1.497),  # 1
    (-0.3134, 0.0146, 1.54814),
    (-1.2481, 0.0024, None),
    (0.1206, 0.0122, 1.74),
    (0.0746, 0.0605, 1.497),  # 5
    (0.1401, 0.0464, None),
    (-0.1609, 0.0122, 1.713),
    (0.1086, 0.0389, 1.5927),
    (-0.1111, 0.1277, None),
    (-0.0845, 0.0163, 1.52682),  # 10
    (0.1504, 0.1226, None),
    (0.82, 0.0305, 1.641),
    (-0.1601, 0.06392, None),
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
