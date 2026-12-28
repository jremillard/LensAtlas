"""US5739958A/embodiment-5: microscope objective, 12 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (23.7958, 2.5, 1.84666),  # 1
    (-4.2614, 0.9, 1.74),
    (8.4468, 3.0, None),
    (-3.0488, 5.9355, 1.52944),
    (11.1787, 7.0168, 1.497),  # 5
    (-8.35, 0.2, None),
    (28.4429, 1.1, 1.883),
    (9.8799, 3.5, 1.43875),
    (-29.5303, 1.626, None),
    (11.8392, 4.5, 1.43875),  # 10
    (-16.4265, 1.0, 1.6134),
    (16.8675, 2.5, 1.43875),
    (-89.6205, 1.9951, None),
    (11.4323, 4.0, 1.43875),
    (-12.5729, 1.25, 1.6445),  # 15
    (-24.5759, 0.2, None),
    (5.7706, 2.0003, 1.883),
    (10.6324, 3.95, None),
    (0.0, 1.2, 1.52289),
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
