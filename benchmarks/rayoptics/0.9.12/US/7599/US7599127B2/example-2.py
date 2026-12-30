"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.61053, 10.42386, 0.911616),
    2: (6.69822, 14.08066, 0.911391),
    3: (1.86479, 21.29803, 0.910796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8678, 0.00020972, 1.5784e-05, -1.4532e-06, 5.6321e-08, -5.0215e-10),
    5: (-0.5742, 0.00046644, 2.0656e-05, 1.668e-06, 9.4682e-10, 0.0),
    10: (-8.6137, 0.00090372, 6.5266e-05, 9.096e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (141.0413, 1.2, 1.8061),  # 1
        (4.8494, 2.1, None),
        (9.0059, 1.6, 1.808095),
        (21.2511, d4, None),
        (5.2425, 1.8814, 1.693501),  # 5
        (95.8418, 0.3165, None),
        (0.0, 0.5165, None),
        (-13.5131, 0.8, 1.720467),
        (4.5, 2.2, 1.58913),
        (-11.9515, d10, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
