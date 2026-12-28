"""US6501603B2/embodiment-1: microscope objective, 15 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (12.9456, 4.3, 1.59551),  # 1
    (275.8289, 4.2061, 1.58313),
    (9.5247, 7.7007, None),
    (-8.0217, 1.3, 1.5213),
    (15.1795, 5.293, 1.497),  # 5
    (-10.0545, 0.15, None),
    (33.7967, 4.0077, 1.56907),
    (117.7917, 0.2, None),
    (15.2713, 5.6154, 1.497),
    (-10.5297, 1.25, 1.52944),  # 10
    (11.5515, 6.4169, None),
    (-6.3567, 1.38, 1.52944),
    (46.1798, 5.15, 1.497),
    (-12.4106, 0.2, None),
    (65.8633, 4.2443, 1.56907),  # 15
    (-16.6372, 0.2, None),
    (16.7495, 5.15, 1.43875),
    (-16.0509, 1.4, 1.755),
    (11.8551, 4.65, 1.43875),
    (-14.8325, 0.15, None),  # 20
    (6.7964, 3.5, 1.56907),
    (8.2501, 0.2, None),
    (5.4698, 4.8257, 1.755),
    (4.8742, 1.4, None),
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
