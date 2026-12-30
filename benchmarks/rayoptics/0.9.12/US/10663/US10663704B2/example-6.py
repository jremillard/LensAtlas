"""Zoom lens, 12 elements, 18.57 to 53.65 mm, f/3.86 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (4.81088, 0.2, 4.00268, 11.38347, 17.650112),
    2: (6.01996, 1.76658, 3.19861, 4.52189, 28.154072),
    3: (9.3958, 15.19035, 4.39731, 0.19742, 34.477406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-671200001.0, -0.000146479, -5.4484e-07, -2.43857e-08, -1.48292e-10),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.2988, 0.8, 1.846663),  # 1
        (22.93, 6.9961, 1.816),
        (114.2134, d3, None),
        (35.9155, 0.8, 1.910822),
        (10.5558, 7.1298, None),  # 5
        (-82.0417, 0.8, 1.743197),
        (20.5024, 0.2, None),
        (17.2134, 3.1607, 1.92286),
        (-4490.3075, d9, None),
        (-29.7462, 0.8, 1.806099),  # 10
        (-109.4759, d11, None),
        (-377.5996, 1.0745, 1.804199),
        (-63.0373, 0.2, None),
        (13.6966, 2.6756, 1.7725),
        (-24.3635, 0.8, 1.846663),  # 15
        (116.0533, 1.0643, None),
        (0.0, 7.5048, None),
        (65996.0514, 2.4131, 1.65844),
        (-9.9097, 0.8, 1.883),
        (-696.0403, 5.3367, None),  # 20
        (28.8802, 2.0264, 1.680436),
        (93.8568, d22, None),  # 22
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.88)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
