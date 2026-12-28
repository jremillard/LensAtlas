"""US12585098B2/embodiment-1: microscope objective, 12 elements, 190.11 mm, NA 0.022. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.36475

ROWS = [  # radius (0 is flat), thickness, index
    (16.408, 1.904, 1.497),  # 1
    (-185.888, 0.25, None),
    (31.455, 1.616, 1.497),
    (-45.872, 0.724, None),
    (-37.557, 1.0, 1.816),  # 5
    (32.202, 2.141, None),
    (0.0, 16.071, None),
    (18.06, 1.0, 1.816),
    (9.643, 0.413, None),
    (9.078, 2.282, 1.6201),  # 10
    (-17.885, 0.577, None),
    (-14.166, 1.0, 1.816),
    (21.012, 28.541, None),
    (-653.789, 1.0, 1.816),
    (91.813, 5.531, None),  # 15
    (-10.968, 1.0, 1.816),
    (89.43, 0.331, None),
    (69.125, 3.458, 1.4378),
    (-22.961, 0.25, None),
    (-34854.075, 1.0, 1.816),  # 20
    (68.065, 0.811, None),
    (114.563, 6.687, 1.5046),
    (-16.448, 0.25, None),
    (-400.0, 3.349, 1.6201),
    (-34.457, 21.0, None),  # 25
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
