"""US10948704B2/objective-3: microscope objective, 13 elements, 4.5 mm, NA 0.945. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d0, d1, d5, d8
    1: (8.505, 0.17, 0.411, 0.766, 0.742),
    2: (8.505, 0.11, 0.441, 1.178, 0.33),
    3: (8.505, 0.23, 0.382, 0.33, 1.178),
}


def rows(d0, d1, d5, d8):
    """Radius (0 is flat), thickness, index."""
    return [
        (7.2219, 2.219, 1.7434),  # 1
        (12.8369, 0.873, None),
        (9.3597, 1.541, 1.51825),
        (4.5391, 3.857, None),
        (-7.744, 1.0, 1.88815),  # 5
        (6.1667, 4.787, 1.49846),
        (-13.9497, 0.3, None),
        (32.513, 4.219, 1.43986),
        (-6.6859, 1.55, 1.48915),
        (10.3782, 6.847, 1.43986),  # 10
        (-11.6236, 0.3, None),
        (10.4578, 6.788, 1.43986),
        (-15.0477, 1.5, 1.61664),
        (-71.1197, d8, None),
        (14.198, 3.875, 1.43986),  # 15
        (-12.7782, 1.2, 1.64132),
        (45.764, d5, None),
        (5.5255, 2.241, 1.57098),
        (7.2937, 0.2, None),
        (3.3487, 3.681, 1.77621),  # 20
        (3.0339, d1, None),
        (0.0, d0, 1.52626),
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
    if position == 1:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
