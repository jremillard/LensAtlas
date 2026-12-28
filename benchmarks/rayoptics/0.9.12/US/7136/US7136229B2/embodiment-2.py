"""US7136229B2/embodiment-2: stereo microscope objective, 5 elements, 78.5 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 46.993

ROWS = [  # radius (0 is flat), thickness, index
    (-30.288, 4.0, 1.6164),  # 1
    (-769.5, 0.85, None),
    (-415.764, 16.0, 1.6203),
    (-42.475, 1.85, None),
    (105.075, 13.0, 1.4985),  # 5
    (-76.627, 0.15, None),
    (73.918, 12.0, 1.4985),
    (-160.878, 3.01, None),
    (-87.219, 4.0, 1.6164),
    (169.194, 77.3, None),  # 10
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
