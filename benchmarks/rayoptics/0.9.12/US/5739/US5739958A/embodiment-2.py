"""US5739958A/embodiment-2: microscope objective, 11 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (55.8895, 2.0, 1.84666),  # 1
    (-7.7796, 0.9, 1.6765),
    (16.3696, 10.567, None),
    (-3.156, 3.1816, 1.6134),
    (0.0, 5.6637, 1.497),  # 5
    (-6.4644, 0.2, None),
    (50.7371, 1.04, 1.883),
    (8.2659, 3.5, 1.43875),
    (-19.1216, 0.8385, None),
    (9.5328, 4.5, 1.43875),  # 10
    (-12.8924, 0.8, 1.57041),
    (7.2265, 4.5, 1.43875),
    (-19.2425, 0.9481, None),
    (9.1673, 2.8, 1.497),
    (61.9075, 0.1016, None),  # 15
    (5.9568, 2.0, 1.883),
    (12.7415, 3.559, None),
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
