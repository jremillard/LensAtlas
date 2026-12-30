"""Zoom lens, 13 elements, 1 to 32.844 mm, f/3.51 to 7.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d23, d27
    1: (0.15801, 5.98317, 0.63102, 2.10126, 0.191906),
    2: (5.32566, 1.77271, 3.60864, 1.3341, 0.191941),
    3: (9.14383, 0.38375, 3.37272, 3.23919, 0.191988),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-0.6215, 0.000281952, 0.0),
    16: (0.0, 0.0171338, -0.00318963),
    24: (4.0998, 0.000889882, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (19.71912, 0.21445, 1.801),  # 1
        (7.61617, 0.83521, 1.497),
        (-51.61073, 0.02258, None),
        (8.12988, 0.58691, 1.603),
        (136.27818, d5, None),  # 5
        (29.81441, 0.11287, 1.788),
        (1.46108, 0.79007, None),
        (-3.21279, 0.12415, 1.903658),
        (14.58795, 0.02257, None),
        (3.53665, 0.58691, 1.92286),  # 10
        (-3.53643, 0.07111, None),
        (-2.52745, 0.12415, 1.8044),
        (129.75512, d13, None),
        (0.0, 0.15801, None),
        (1.65103, 0.49661, 1.497103),  # 15
        (-5.88131, 0.02257, None),
        (1.75951, 0.49661, 1.53172),
        (-1316.98524, 0.09029, 1.910822),
        (1.36799, 0.14673, None),
        (3.69061, 0.38375, 1.497),  # 20
        (-3.69039, d21, None),
        (3.21095, 0.13544, 1.497),
        (1.4624, d23, None),
        (3.02088, 0.49661, 1.5311),
        (-10.85897, 0.13544, None),  # 25
        (0.0, 0.16027, 1.5168),
        (0.0, d27, None),  # 27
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
