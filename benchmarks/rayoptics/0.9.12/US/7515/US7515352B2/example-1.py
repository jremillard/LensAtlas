"""US7515352B2/example-1: zoom lens, 13 elements, 6.51 to 30.72 mm, f/3.67 to 4.55. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d10, d15, d21, d28
    1: (6.51, 3.67, 1.19992, 12.2864, 8.98726, 2.98109),
    2: (18.81, 4.68, 8.623, 4.86332, 3.47774, 8.49052),
    3: (30.72, 4.55, 12.28629, 1.19995, 3.98915, 7.97915),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (1.9632, 1.5523e-05, -6.5124e-09, 2.1823e-09, -3.2458e-11),
    12: (-3.1186, 0.00040357, -1.3338e-06, 0.0, 0.0),
    18: (-13.3215, 5.929e-05, -7.1222e-07, -8.6953e-08, 0.0),
    23: (-70.5236, -0.0010221, 7.4326e-05, -3.6168e-06, 7.4998e-08),
}  # fmt: skip


def rows(d10, d15, d21, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.0078, 1.0, (1.84666, 23.78)),  # 1
        (11.92, 3.0, None),
        (0.0, 6.0, (1.804, 46.57)),
        (0.0, 0.0, (1.804, 46.57)),
        (0.0, 6.0, (1.804, 46.57)),  # 5
        (0.0, 0.2, None),
        (172.9183, 2.1, (1.62263, 58.19)),
        (-21.5758, 0.2, None),
        (16.2691, 2.2, (1.49782, 82.56)),
        (-78.0069, d10, None),  # 10
        (-29.6692, 0.8, (1.8208, 42.71)),
        (9.2335, 1.15, None),
        (-9.3606, 0.8, (1.754998, 52.32)),
        (10.527, 1.8, (1.84666, 23.78)),
        (-21.0946, d15, None),  # 15
        (0.0, 0.2, None),  # 16: stop
        (7.5249, 2.2, (1.62263, 58.19)),
        (-33.6584, 0.2, None),
        (7.1581, 2.3, (1.603001, 65.44)),
        (-8.4228, 0.8, (1.882997, 40.76)),  # 20
        (5.4883, d21, None),
        (7.4598, 2.7, (1.51633, 64.06)),
        (-19.5058, 0.2, None),
        (10.6948, 2.8, (1.49782, 82.56)),
        (-7.0556, 0.8, (1.882997, 40.76)),  # 25
        (7.1661, 0.9, None),
        (8.2394, 1.8, (1.48749, 70.23)),
        (541.6317, d28, None),
        (0.0, 1.65, (1.54437, 70.51)),
        (0.0, 0.5, None),  # 30
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
