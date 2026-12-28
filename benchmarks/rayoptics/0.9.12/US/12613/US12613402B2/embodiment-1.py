"""US12613402B2/embodiment-1: microscope objective, 6 elements, 40.014 mm, NA 0.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.2039

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.46, None),  # 1
    (51.81, 5.2, 1.6584),
    (-28.94, 1.27, None),
    (-15.58, 3.9, 1.5168),
    (15.58, 3.29, None),  # 5
    (397.44, 9.6, 1.497),
    (-12.82, 0.5, None),
    (29.44, 4.87, 1.497),
    (-29.44, 1.91, None),
    (-13.37, 1.8, 1.7433),  # 10
    (17.82, 2.24, None),
    (32.35, 9.48, 1.497),
    (-12.82, 42.98, None),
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
