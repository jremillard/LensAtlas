"""Zoom projector lens 350 to 700 mm, F/4.5, with plastic aspheres, for a flat display. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d19
    1: (8.5645, 204.7524, -149.3006),
    2: (64.4775, 0.2, -0.6612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -3.4433e-08, -1.795e-12, 3.6124e-16, -1.1122e-19, 1.3025e-23, -5.2557e-28),
    13: (0.0, -1.5099e-08, -1.5738e-12, -1.0528e-16, -5.2941e-21, -3.1255e-25, -1.6262e-29),
    18: (0.0, -1.3605e-07, -9.4245e-12, 7.0024e-16, -3.0411e-19, 2.0568e-23, -1.3422e-27),
}  # fmt: skip


def rows(d5, d11, d19):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 15.0, None),  # 1
        (1284.4359, 14.0, 1.58482),
        (169.8491, 24.41682, None),
        (212.1903, 34.0, 1.51872),
        (-286.4625, d5, None),  # 5
        (-208.7216, 9.0, 1.49354),
        (669.6813, 0.2, None),
        (439.5682, 11.0, 1.49354),
        (125.8011, 6.58892, None),
        (144.1627, 14.0, 1.76859),  # 10
        (260.0031, d11, None),
        (153.0303, 24.0, 1.49354),
        (903.3169, 0.2, None),
        (218.9853, 25.89357, 1.51872),
        (-342.6197, 3.08925, None),  # 15
        (-260.5514, 14.0, 1.81265),
        (-2867.9861, 88.59519, None),
        (-371.4034, 15.0, 1.49354),
        (-1102.947, d19, None),
        (0.0, 489.9855, None),  # 20
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
