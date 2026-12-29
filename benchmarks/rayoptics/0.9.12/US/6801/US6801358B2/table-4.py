"""US6801358B2/table-4: catadioptric microscope objective, 15 elements, 10.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 1
EPD = 0.53552

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.0, None),  # 1: stop
    (-228.09, 4.0, 1.558611),
    (-26.271, 34.743, None),
    (27.34, 2.5, 1.558611),
    (78.838, 10.0, None),  # 5
    (0.0, 0.0, "mirror"),
    (0.0, -75.368, None),
    (332.074, -6.0, 1.558611),
    (75.615, -84.484, None),
    (53.058, -7.0, 1.558611),  # 10
    (129.105, -12.0, None),
    (40.981, -7.0, 1.558611),
    (128.091, -7.48, None),
    (69.614, 7.48, "mirror"),
    (128.091, 7.0, 1.558611),  # 15
    (40.981, 12.0, None),
    (129.105, 7.0, 1.558611),
    (53.058, 84.484, None),
    (75.615, 6.0, 1.558611),
    (332.074, 75.368, None),  # 20
    (0.0, 39.173, None),
    (24.018, 15.0, 1.558611),
    (26.501, 24.354, None),
    (-15.238, 13.419, 1.558611),
    (-26.901, 1.0, None),  # 25
    (355.973, 7.0, 1.558611),
    (-56.508, 110.232, None),
    (58.858, 10.0, 1.558611),
    (1338.307, 6.0469, None),
    (-54.89, 10.0, 1.558611),  # 30
    (-72.556, 26.319, None),
    (-308.917, 6.5, 1.558611),
    (-95.467, 1.0, None),
    (34.0794, 8.0, 1.558611),
    (110.3, 1.0, None),  # 35
    (16.407, 9.697, 1.558611),
    (29.683, 11.927, None),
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
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
