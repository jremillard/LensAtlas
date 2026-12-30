"""Zoom lens, 10 elements, 5.15 to 14.58 mm, f/3.57 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d24
    1: (0.8, 5.956, 7.12, 1.0, 0.99),
    2: (4.059, 2.695, 4.489, 3.631, 0.99),
    3: (6.256, 0.5, 1.5, 6.62, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000123023, 6.47597e-06, -2.73536e-07, 7.3189e-09),
    6: (0.0, -5.43948e-05, 7.15252e-06, -3.12731e-07, 7.97487e-09),
    12: (0.0, -0.000210634, -1.33435e-06, 2.40134e-07, -7.34445e-09),
    15: (0.0, -0.000135241, 9.37743e-06, -4.47298e-07, 2.77759e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (16.818, 0.9, 1.93323),  # 1
        (6.891, 3.032, None),
        (0.0, 10.0, 1.83962),
        (0.0, 0.2, None),
        (20.194, 2.227, 1.77173),  # 5
        (-14.309, d6, None),
        (28.146, 0.5, 1.88815),
        (6.851, 1.067, None),
        (-10.025, 0.45, 1.6998),
        (6.776, 0.996, 1.85505),  # 10
        (23.912, d11, None),
        (11.819, 1.349, 1.81081),
        (-71.148, 1.0, None),
        (0.0, d14, None),
        (13.23, 2.787, 1.58547),  # 15
        (-5.025, 0.6, 1.85505),
        (-9.281, d17, None),
        (19.92, 0.5, 1.83932),
        (4.91, 2.279, 1.48914),
        (-400.0, 6.752, None),  # 20
        (0.0, 1.1, 1.51872),
        (0.0, 1.12, None),
        (0.0, 0.5, 1.51872),
        (0.0, d24, None),  # 24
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
