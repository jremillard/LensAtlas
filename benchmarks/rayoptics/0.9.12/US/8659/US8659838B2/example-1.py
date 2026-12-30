"""Miniature camera lens, 5 elements, 4.644 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.6125

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.13735, -0.0013036, -0.0024955, -0.0018625, 0.0016362, 0.0018966, -0.003715),
    2: (19.838, 0.022024, -0.0040466, -0.0031273, -0.0052809, -0.014438, 0.0018082),
    4: (-3.3496, -0.05259, 0.063796, -0.03578, -0.024538, -0.029979, 0.037822),
    5: (-5.3443, 0.029361, 0.041589, -0.014496, -0.018974, 0.0092883, -0.00071841),
    6: (-24.906, -0.028092, 0.0006297, 0.024347, 0.0051055, 0.0019818, -0.0038256),
    7: (0.91778, -0.011965, 0.00060936, 5.6509e-05, 0.0018772, 0.00092145, 0.00015745),
    8: (-0.032381, -0.018659, 0.022732, 0.0028373, -0.0021079, 0.00037337, 8.3156e-05),
    9: (-2.6643, -0.080075, 0.027407, -0.0016951, 8.7135e-05, -3.6247e-05, 5.2211e-07),
    10: (-29.994, -0.041731, 0.007026, -7.5662e-05, -0.00012628, 2.2481e-05, -1.3539e-06),
    11: (-12.896, -0.029764, 0.0042341, -0.00070746, 8.4266e-05, -6.3061e-06, 2.2426e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.11, 0.71, 1.5447),  # 1
    (-12.785, 0.02, None),
    (0.0, 0.065, None),
    (4.589, 0.3, 1.632),
    (1.796, 0.41, None),  # 5
    (-11.62, 0.71, 1.5447),
    (-2.78, 0.655, None),
    (-1.739, 0.71, 1.5447),
    (-1.083, 0.54, None),
    (-3.659, 0.45, 1.5447),  # 10
    (2.252, 0.6, None),
    (0.0, 0.145, 1.51633),
    (0.0, 0.385, None),  # 13
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
lens = build(ROWS, angle=37.004)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
