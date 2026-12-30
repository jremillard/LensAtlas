"""Zoom lens, 14 elements, 10.46 to 109.66 mm, f/2.98 to 5.84. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d26, d32
    1: (3.51007, 1.2, 17.9482, 4.0, 16.6828, 0.492601),
    2: (4.53561, 3.9752, 11.7968, 3.2562, 23.4049, 0.49445),
    3: (7.86667, 16.4679, 5.6218, 2.3282, 38.8279, 0.491395),
    4: (18.7774, 33.9975, 1.1, 1.554, 50.6064, 0.495123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1919, -2.0772e-05, -3.4885e-07, 4.1544e-09, -9.2312e-11),
    21: (6.2797, -0.00013863, -1.2499e-06, 1.7711e-08, -1.3519e-10),
    23: (-5.6773, 0.00013338, 1.1314e-06, -1.6398e-08, 9.6931e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (55.3286, 1.2, 1.92286),  # 1
        (41.2046, 3.97, 1.497),
        (-1382.8047, 0.5, None),
        (40.7219, 2.84, 1.603),
        (101.6759, d5, None),  # 5
        (371.2084, 1.0, 1.80139),
        (9.7057, 3.86, None),
        (-72.6688, 0.85, 1.816),
        (24.8973, 0.1, None),
        (18.5207, 3.55, 1.8081),  # 10
        (-27.1812, 0.45, None),
        (-20.6629, 0.85, 1.7725),
        (60.2134, d13, None),
        (0.0, 0.1, None),
        (19.1988, 2.3, 1.603),  # 15
        (-36.1506, 0.23, None),
        (20.2585, 2.52, 1.51633),
        (-21.0481, 0.8, 1.85026),
        (-194.809, 1.91, None),
        (-12.9724, 1.0, 1.80139),  # 20
        (-63.0659, d21, None),
        (19.4562, 3.5, 1.61881),
        (-21.1844, 0.5, None),
        (64.9068, 0.8, 1.7725),
        (8.862, 2.95, 1.603),  # 25
        (80.4025, d26, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),  # 30
        (0.0, 0.7, 1.5168),
        (0.0, d32, None),  # 32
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
lens = build(table, epd=epd, angle=40.57)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
