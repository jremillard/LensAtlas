"""US8630045B2/example-5: zoom lens, 14 elements, 4.57 to 59.37 mm, f/1.65 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d20, d27
    1: (4.57, 1.65, 0.85, 37.81, 18.61, 6.44),
    2: (59.37, 2.88, 35.75, 2.91, 19.26, 5.78),
}


def rows(d8, d15, d20, d27):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (565.9071, 2.5, (1.805181, 25.42)),  # 1
        (53.046, 4.0, None),
        (217.0424, 4.4, (1.48749, 70.23)),
        (-149.5713, 0.1, None),
        (55.9118, 6.5, (1.48749, 70.23)),  # 5
        (-260.7301, 0.1, None),
        (41.6781, 5.4, (1.712995, 53.87)),
        (386.3808, d8, None),
        (121.0378, 0.7, (1.834807, 42.71)),
        (8.9474, 4.3, None),  # 10
        (-36.1415, 0.7, (1.785896, 44.2)),
        (27.9279, 0.15, None),
        (16.3671, 3.6, (1.805181, 25.42)),
        (-28.5563, 0.71, (1.785896, 44.2)),
        (150.653, d15, None),  # 15
        (0.0, 3.2, None),  # 16: stop
        (123.5123, 1.7, (1.84666, 23.78)),
        (-53.8546, 2.24, None),
        (-17.2584, 0.7, (1.903658, 31.32)),
        (-24.3648, d20, None),  # 20
        (511.6306, 3.0, (1.603112, 60.64)),
        (-22.4037, 0.1, None),
        (35.371, 4.41, (1.48749, 70.23)),
        (-20.6691, 0.75, (1.84666, 23.78)),
        (539.7431, 0.1, None),  # 25
        (24.0122, 3.5, (1.712995, 53.87)),
        (399.554, d27, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),
        (0.0, 2.2, None),  # 30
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
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
