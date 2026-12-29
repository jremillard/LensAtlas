"""US9939609B2/table-6: lens with several focus positions, 17 elements, 3.44 to 3.434 mm. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 20.0
STOP = 1

POSITIONS = {  # focal length, F-number, d9, d27; the patent prints NA 0.42 at the object. F/4 is used here, no result depends on it
    1: (3.4403, 4.0, 22.0, 55.690941),
    2: (3.4372, 4.0, 12.0, 55.756792),
    3: (3.4341, 4.0, 2.0, 55.822568),
}


def rows(d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-27.737, 2.6448, (2.00272, 19.3)),  # 1: stop
        (-18.1003, 0.7, None),
        (-98.6648, 0.7, (2.001, 29.1)),
        (141.2835, 4.4755, (1.497, 81.6)),
        (-21.9253, 0.7, None),  # 5
        (68.8193, 4.5305, (1.437, 95.1)),
        (-28.0073, 0.9, (1.7552, 27.5)),
        (2351.5218, 3.5787, (1.437, 95.1)),
        (-32.0004, d9, None),
        (61.3692, 1.9636, (1.58913, 61.3)),  # 10
        (28.9411, 5.2044, (1.437, 95.1)),
        (-40.734, 13.0064, None),
        (-33.6315, 0.7, (1.8042, 46.5)),
        (-63.6315, 3.5, None),
        (-31.4631, 0.9, (1.5927, 35.4)),  # 15
        (36.1078, 2.4851, (2.00069, 25.5)),
        (128.6248, 2.0, None),
        (63.0214, 1.9535, (1.437, 95.1)),
        (144.9524, 2.3, None),
        (44.2027, 3.3982, (1.497, 81.6)),  # 20
        (-42.1005, 0.9, (2.001, 29.1)),
        (-72.0996, 52.9825, None),
        (37.9894, 3.3085, (1.68893, 31.2)),
        (-12.7828, 0.768, (1.713, 53.9)),
        (54.9823, 21.5405, None),  # 25
        (-10.509, 0.7, (1.8042, 46.5)),
        (-202.9558, d27, None),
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number)).bfl
print(json.dumps(out))
