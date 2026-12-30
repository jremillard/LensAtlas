"""Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.82 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (17.12, 2.97, 7.11),
    2: (7.62, 6.19, 11.35),
    3: (2.09, 5.25, 19.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.93898e-05, 2.0205e-05, -7.16655e-07, 8.24537e-09),
    3: (0.0, -5.40678e-06, 2.18912e-05, -9.29715e-07, 1.29057e-08),
    5: (-1.753, 0.00161802, 1.30324e-05, -5.37442e-07, 4.61596e-08),
    8: (1.235, 0.00246506, 0.00017441, -6.80292e-06, 1.62237e-06),
    10: (0.0, 0.000152134, 1.19379e-05, -1.21368e-06, 4.06969e-08),
}  # fmt: skip


def rows(d3, d9, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-14.017, 0.7, 1.90366),  # 1
        (11.214, 2.45, 1.94595),
        (120.518, d3, None),
        (0.0, -0.4, None),
        (4.995, 2.09, 1.8061),  # 5
        (9.18, 0.91, 1.84666),
        (3.878, 2.0, 1.58313),
        (7.393, 0.74, None),
        (0.0, d9, None),
        (14.0, 1.4, 1.497),  # 10
        (-24.036, 1.0, 1.94595),
        (-23.33, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.42, None),  # 16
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))
