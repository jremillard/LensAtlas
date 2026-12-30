"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d9, d18, d20, d22
    1: (0.531915, 3.1594, 0.7246, 0.2609, 0.7071, 0.6818),
    2: (0.683983, 1.6592, 0.3623, 0.5935, 1.1315, 0.669),
    3: (0.90625, 0.1739, 0.3623, 1.3865, 1.2724, 0.7472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4646, -0.00330393, -0.00147607, 0.000197268, 0.0),
    6: (0.0, 0.00147983, 0.00179167, -0.0015418, 0.000405243),
    10: (0.0, -0.014881, -0.000898425, 0.0022661, 0.0),
    11: (0.0, 0.020548, -0.00167993, 0.00270593, 0.0),
    20: (0.0, 0.0264926, -0.0143041, 0.0175362, -0.0126951),
}  # fmt: skip


def rows(d8, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (6.11606, 0.2029, 1.768015),  # 1
        (1.30728, 0.86957, None),
        (11.33976, 0.26812, 1.816),
        (48.35768, 0.31884, None),
        (-3.47555, 0.11594, 1.58913),  # 5
        (7.58217, 0.02899, None),
        (4.69385, 0.31159, 2.000694),
        (54.61369, d8, None),
        (0.0, d9, None),
        (1.94079, 0.50725, 1.6935),  # 10
        (-5.91435, 0.02899, None),
        (3.05213, 0.3913, 1.497),
        (-4.30391, 0.08696, 1.58144),
        (1.43515, 0.35555, None),
        (4.26684, 0.08696, 1.80518),  # 15
        (1.9694, 0.47826, 1.497),
        (-2.30055, 0.0, None),
        (0.0, d18, None),
        (-38.13994, 0.08696, 1.622625),
        (2.69111, d20, None),  # 20
        (4.3237, 0.57971, 1.618),
        (-4.40644, d22, None),
        (0.0, 0.06812, 1.5168),
        (0.0, 0.11783, None),
        (0.0, 0.10145, 1.5168),  # 25
        (0.0, 0.1855, None),  # 26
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
# From surface 22, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[21:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
