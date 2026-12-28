"""US10042152B2/example-1: microscope objective, 17 elements, 1.8 mm, NA 1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d1, d2, d13, d16
    1: (4.86, 0.13, 0.2446, 0.4373, 1.0288),
    2: (4.86, 0.17, 0.217, 0.9473, 0.5188),
    3: (4.86, 0.19, 0.2036, 1.2273, 0.2388),
}


def rows(d1, d2, d13, d16):
    """Radius (0 is flat), thickness, index."""
    return [
        (5.763, 2.341, 1.738),  # 1
        (60.4766, 1.155, 1.61336),
        (5.9356, 3.74, None),
        (-8.898, 0.7, 1.7725),
        (3.9461, 1.6836, None),  # 5
        (-2.3963, 1.5338, 1.63775),
        (21.3115, 2.5301, 1.497),
        (-5.1797, 0.4775, None),
        (24.9286, 0.8, 1.61336),
        (9.4714, 4.9087, 1.43875),  # 10
        (-5.9012, 1.0, 1.63775),
        (-9.6846, d16, None),
        (19.3175, 5.5131, 1.43875),
        (-7.8248, 1.1, 1.63775),
        (-33.7194, d13, None),  # 15
        (10.9049, 3.9799, 1.43875),
        (2553.4402, 1.15, 1.63775),
        (7.9036, 6.1576, 1.43875),
        (-27.444, 0.1672, None),
        (12.3287, 2.535, 1.59522),  # 20
        (0.0, 0.151, None),
        (5.754, 1.7804, 1.755),
        (6.6855, 0.15, None),
        (3.4688, 2.9493, 1.883),
        (3.8, 1.0038, 1.45852),  # 25
        (0.0, d2, 1.40409),
        (0.0, d1, 1.521),
        (0.0, 0.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
