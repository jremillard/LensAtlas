"""Zoom lens, 7 elements, 4.32 to 24.95 mm, f/2.57 to 6.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.68093, 17.75, 1.51, 2.3, 4.71),
    2: (3.00765, 4.06, 4.85, 5.43, 6.01),
    3: (3.78604, 0.5, 10.81, 11.49, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.84901e-05, -8.33023e-06, 1.22648e-07, -6.728e-10),
    2: (-0.761, 0.000377706, -4.12051e-06, -3.43048e-07, 0.0),
    3: (0.0, 0.000352168, 0.0, 0.0, 0.0),
    4: (0.0, 2.30604e-05, 6.44907e-06, -6.85607e-07, 1.46814e-08),
    6: (-0.373, 0.000247927, -5.02956e-06, 9.20528e-07, 0.0),
    9: (-0.859, -0.000857863, 4.63418e-05, 0.0, 0.0),
    10: (0.0, -0.000274028, 1.38205e-05, 5.74087e-06, 0.0),
    12: (0.0, 0.000827027, -3.68947e-05, 0.0, 0.0),
    14: (0.0, 0.000145508, 2.20566e-06, 4.67234e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (283.133, 0.45, 1.7432),  # 1
        (4.463, 1.3, None),
        (8.45, 2.0, 1.63493),
        (31.322, d4, None),
        (0.0, 0.1, None),  # 5
        (4.583, 1.99, 1.7432),
        (35.623, 0.35, 1.68893),
        (3.996, 0.51, None),
        (5.959, 1.27, 1.497),
        (-13.883, d10, None),  # 10
        (-157.605, 0.5, 1.53071),
        (9.935, d12, None),
        (69.552, 1.8, 1.53071),
        (-10.363, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=47.395)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
