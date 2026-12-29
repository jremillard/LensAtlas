"""US7782539B2/table-a-glycerine: microscope objective, 10 elements, 6.58 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1

POSITIONS = {  # entrance pupil diameter, A0, A1, A2, CG
    1: (10.535, 0.769, 0.495, 5.16, 0.0),
    2: (10.521, 0.6, 0.521, 5.106, 0.17),
}


def rows(A0, A1, A2, CG):
    """Radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.15, None),  # 1: stop
        (7.3918, 2.83, 1.597),
        (6.5879, 4.2, None),
        (-6.8786, 7.0, 1.82),
        (-10.145, 0.356, None),  # 5
        (175.29, 1.1, 1.617),
        (7.6076, 5.8, 1.53),
        (-24.057, 0.1, None),
        (14.227, 5.0, 1.53),
        (-8.9125, 1.1, 1.641),  # 10
        (34.475, 2.3, None),
        (-10.292, 4.5, 1.551),
        (-10.145, A2, None),
        (10.984, 2.0, 1.53),
        (-43.401, A1, None),  # 15
        (5.233, 4.99, 1.888),
        (1.3725, 0.5, 1.489),
        (0.0, A0, 1.4746),
        (0.0, CG, 1.525),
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = float(lens.fl_obj)
print(json.dumps(out))
