"""Compact zoom with a diffractive surface, 39.34 to 101.32 mm, example 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (13.55177, 8.94),
    2: (5.87277, 32.89),
    3: (1.08454, 71.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (81.9415, 9.23105e-05, 8.45423e-07, 3.04438e-10, -4.08688e-11, -2.06011e-13),
    2: (211.926, 0.000188966, 1.45638e-06, 1.50672e-08, -1.93638e-10, 2.1775e-12),
    7: (-35.7756, 2.77722e-05, 7.6538e-07, 4.06301e-09, 5.59848e-11, 0.0),
    8: (-28.146, -8.30191e-06, -1.91275e-07, -4.57137e-10, -1.08375e-10, 0.0),
    9: (-28.1547, -8.33838e-06, -1.90523e-07, -4.64562e-10, -1.084e-10, 0.0),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (101.71139, 2.0, 1.49241),  # 1
        (122.06236, 6.15631, None),
        (561.64371, 1.5, 1.62004),
        (18.20739, 6.83336, 1.52542),
        (-13.60769, 1.0, None),  # 5
        (0.0, d6, None),
        (-30.54699, 2.0, 1.49241),
        (-30.0766, 0.0, 1001.0),
        (-30.0775, 5.80226, None),
        (-9.41607, 1.5, 1.51633),  # 10
        (-26.09511, d11, None),  # 11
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
