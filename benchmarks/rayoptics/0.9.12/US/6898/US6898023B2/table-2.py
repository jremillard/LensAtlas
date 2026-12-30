"""Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 4.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (1.0, 5.7, 4.655, 0.99989),
    2: (2.982, 1.413, 6.96, 0.999771),
    3: (1.318, 0.8, 9.237, 0.999904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.487, -0.0006882592, 6.217665e-06, 1.615279e-06, -3.138584e-07),
    8: (-2.0, 0.0005790936, 5.066817e-05, -8.724338e-06, -1.568151e-06),
    11: (-16.6, 0.0001230093, -0.0001160219, -1.716015e-05, -9.113209e-07),
    12: (-28.0, -0.00145077, -0.0002387584, -1.219637e-05, -4.467548e-07),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-32.751, 1.25, 1.50914),  # 1
        (3.427, 1.7, None),
        (0.0, 4.7, 1.58385),
        (0.0, d4, None),
        (-45.0, 1.25, 1.50914),  # 5
        (45.0, d6, None),
        (0.0, 0.0, None),
        (4.8, 3.0, 1.50914),
        (-8.084, 0.8, None),
        (-39.076, 1.5, 1.58385),  # 10
        (20.91, 0.9, None),
        (18.039, 2.0, 1.50914),
        (-73.116, d13, None),
        (0.0, 1.2, 1.5168),
        (0.0, d15, None),  # 15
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
