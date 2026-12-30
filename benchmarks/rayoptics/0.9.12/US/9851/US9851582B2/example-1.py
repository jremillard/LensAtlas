"""Zoom lens, 15 elements, 9.3 to 43.7 mm, f/2.06 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d25, d28
    1: (4.51456, 1.15, 39.12, 17.44, 4.14, 18.29),
    2: (8.98462, 21.6, 18.68, 4.21, 8.89, 26.77),
    3: (16.4906, 35.22, 5.05, 3.09, 2.27, 34.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-3.30425, 4.34285e-05, -1.56281e-07, 9.39308e-10, -1.77648e-12),
    16: (-29.784, -1.26495e-05, 9.80886e-08, -8.57213e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (87.623, 2.7, 1.85478),  # 1
        (50.853, 10.7, 1.497),
        (970.631, 0.17, None),
        (66.904, 5.38, 1.83481),
        (272.955, d5, None),  # 5
        (1524.393, 1.36, 1.83481),
        (16.865, 6.23, None),
        (-175.054, 1.01, 1.60311),
        (50.468, 3.57, None),
        (-35.069, 1.21, 1.48749),  # 10
        (776.374, 1.88, None),
        (57.431, 2.06, 1.95906),
        (1309.647, d13, None),
        (0.0, d14, None),
        (19.977, 4.64, 1.58313),  # 15
        (-46.389, 4.25, None),
        (-3272.901, 0.67, 1.60342),
        (18.975, 6.94, None),
        (1328.858, 5.13, 1.48749),
        (-22.78, 0.17, None),  # 20
        (-42.36, 0.7, 1.58144),
        (40.245, 1.64, None),
        (37.811, 4.79, 1.48749),
        (-18.687, 0.78, 1.744),
        (-37.779, d25, None),  # 25
        (38.676, 6.52, 1.497),
        (-17.346, 1.09, 1.51742),
        (-59.717, d28, None),
        (0.0, 2.78, 1.51633),
        (0.0, 1.0, None),  # 30
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=42.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=18.8)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
lens = build(table, epd=epd, angle=10.4)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
