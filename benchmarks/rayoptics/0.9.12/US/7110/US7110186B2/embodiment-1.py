"""Zoom lens, 10 elements, 5.66 to 16.02 mm, f/3.6 to 3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d24
    1: (0.8, 5.528, 6.522, 1.0, 0.99),
    2: (3.765, 2.563, 4.142, 3.38, 0.99),
    3: (5.828, 0.5, 1.5, 6.022, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.90946e-05, 3.56844e-06, -1.14056e-07, 2.05596e-09),
    6: (0.0, -2.46753e-05, 4.77309e-06, -1.72616e-07, 3.08678e-09),
    12: (0.0, -0.000219817, 8.64301e-07, -7.24639e-07, 8.86169e-08),
    15: (0.0, -0.00021102, 9.34006e-06, -4.27936e-07, 2.53006e-08),
}  # fmt: skip


def rows(d6, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (18.85, 0.65, 1.93323),  # 1
        (7.895, 2.679, None),
        (0.0, 10.0, 1.83962),
        (0.0, 0.2, None),
        (15.469, 2.205, 1.77173),  # 5
        (-17.407, d6, None),
        (31.101, 0.5, 1.88815),
        (6.777, 1.021, None),
        (-8.746, 0.45, 1.6998),
        (6.823, 0.954, 1.85505),  # 10
        (22.9, d11, None),
        (12.202, 1.347, 1.81081),
        (-43.386, 1.0, None),
        (0.0, d14, None),
        (12.708, 2.639, 1.58547),  # 15
        (-5.0228, 0.6, 1.85505),
        (-8.941, d17, None),
        (25.643, 0.5, 1.83932),
        (4.988, 2.162, 1.48914),
        (-254.055, 7.107, None),  # 20
        (0.0, 1.0, 1.51872),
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
