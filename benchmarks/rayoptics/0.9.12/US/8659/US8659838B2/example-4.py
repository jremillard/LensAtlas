"""Miniature camera lens, 5 elements, 4.549 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.57951

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.33237, 0.0034378, 0.0038374, -0.003532, 0.0064216, 0.010336, -0.0098057),
    3: (-30.0, 0.039813, -0.0016793, 0.016248, 0.012872, -0.00076262, -0.0060888),
    4: (-1.9269, -0.041546, 0.036, -0.0014197, -0.0013368, -0.0018049, -0.0014206),
    5: (-6.492, 0.016004, 0.027946, -0.01017, 0.00087064, -0.0014371, 0.00087548),
    6: (-30.0, -0.026372, -0.001285, 0.0086676, 0.0020735, 0.0003347, -0.00050924),
    7: (1.138, -0.014195, -0.0040305, -0.00013371, 0.00079556, 0.00028981, 8.3163e-05),
    8: (-0.055814, 0.014907, 0.0011162, 0.00065121, -0.00027243, -3.9159e-05, 2.8576e-05),
    9: (-3.09, -0.042743, 0.018426, -0.0022844, 0.00011276, -1.3921e-05, 4.8328e-06),
    10: (22.413, -0.046008, 0.0072016, -0.00015438, -0.00011167, 2.4325e-05, -1.589e-06),
    11: (-7.4294, -0.034065, 0.0062038, -0.00091923, 7.4308e-05, -3.1095e-06, 6.1432e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.035, 0.74, 1.5447),
    (-17.714, 0.05, None),
    (6.907, 0.3, 1.632),
    (2.092, 0.488, None),  # 5
    (-24.385, 0.748, 1.5447),
    (-3.666, 0.434, None),
    (-2.349, 0.716, 1.5447),
    (-1.231, 0.59, None),
    (-16.054, 0.45, 1.5447),  # 10
    (1.55, 0.6, None),
    (0.0, 0.145, 1.51633),
    (0.0, 0.44, None),  # 13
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
lens = build(ROWS, angle=37.602)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
