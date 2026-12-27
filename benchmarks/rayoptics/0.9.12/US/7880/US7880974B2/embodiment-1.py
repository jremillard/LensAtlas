"""US7880974B2/embodiment-1: zoom lens, 6 elements, 4.3 to 21.5 mm, f/2.42 to 6.22. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.3, 2.42, 17.738, 3.672, 2.959),
    2: (9.6, 3.6, 5.804, 10.231, 2.446),
    3: (21.5, 6.22, 0.3, 22.799, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-10.2254, -1.56066e-05, 6.42187e-06, -1.06845e-07, 5.41283e-10),
    2: (-0.258984, -4.1713e-04, 3.01724e-05, -7.88384e-07, 8.908e-09),
    3: (1.53691, -4.06069e-04, 2.24365e-05, -5.97089e-07, 2.85929e-09),
    4: (15.2332, -3.27571e-04, 1.76667e-05, -4.47498e-07, 3.63841e-10),
    6: (0.758226, -1.63768e-03, -7.24417e-05, -6.04254e-07, -8.31043e-07),
    7: (-19.9931, -2.51021e-04, -3.27509e-05, -3.27582e-06, -3.59466e-07),
    11: (13.7067, 2.57947e-04, -3.59043e-05, 1.88656e-06, -4.07037e-08),
    12: (8.81362, 1.0661e-03, -3.49601e-05, 1.4187e-06, -1.61585e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-51.514, 1.05, (1.85135, 40.1)),  # 1
        (7.311, 1.85, None),
        (14.569, 1.8, (2.00178, 19.3)),
        (52.197, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.482, 1.65, (1.62263, 58.2)),
        (-21.626, 0.15, None),
        (9.266, 1.4, (1.816, 46.6)),
        (-13.371, 0.4, (1.69895, 30.1)),
        (3.594, d10, None),  # 10
        (27.271, 1.62, (1.6935, 53.2)),
        (-16.772, d12, None),
        (0.0, 0.4, (1.51872, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51872, 64.2)),  # 15
        (0.0, 0.5, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
