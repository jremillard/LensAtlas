"""US7199938B2/table-7: microscope objective, 14 elements, 1.21 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d9, d12
    1: (3.509, 0.58515, 0.54485),
    2: (3.509, 0.7, 0.43),
    3: (3.509, 0.81577, 0.31423),
}


def rows(d9, d12):
    """Radius (0 is flat), thickness, index."""
    return [
        (6.193, 2.616, 1.673),  # 1
        (-7.7916, 3.696, 1.51633),
        (1.485, 2.8153, None),
        (-1.8523, 1.0, 1.63775),
        (4.6361, 4.9786, 1.497),  # 5
        (-4.323, 1.0221, None),
        (-26.999, 1.4051, 1.63775),
        (9.591, 5.1007, 1.497),
        (-7.2943, d12, None),
        (24.3361, 1.4979, 1.755),  # 10
        (6.2339, 3.9663, 1.43875),
        (-22.6623, d9, None),
        (10.309, 4.6473, 1.43875),
        (-7.7262, 1.4689, 1.755),
        (13.1802, 4.6167, 1.43875),  # 15
        (-7.6764, 0.6799, None),
        (5.192, 3.5392, 1.497),
        (31.9155, 0.4532, None),
        (1.762, 1.69, 1.7725),
        (1.609, 0.6, 1.51633),  # 20
        (0.0, 0.19788, None),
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
