"""Zoom lens, 19 elements, 24.72 to 194 mm, f/4.12 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d6, d14, d22, d31, d35
    1: (6.0, 1.7322, 20.01315, 13.56296, 9.90112, 11.754837),
    2: (8.77261, 15.73205, 10.99318, 6.37783, 17.08625, 21.367493),
    3: (16.6667, 40.41864, 5.91904, 3.44003, 20.02405, 31.305449),
    4: (29.846, 55.46338, 1.09143, 1.69135, 21.77273, 39.326865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, 2.9147e-05, -1.17772e-07, 9.21285e-10, -5.94865e-12, 1.4842e-14),
    31: (0.0, -5.8391e-06, 1.34714e-07, -1.32747e-09, 8.60735e-12, -2.2325e-14),
    33: (0.0, 4.26328e-06, -4.06929e-09, 4.06528e-11, -1.2214e-13, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (181.0189, 2.0855, 1.90366),  # 1
        (74.7364, 0.8982, None),
        (78.3131, 6.0267, 1.59319),
        (-878.349, 0.1429, None),
        (65.0716, 4.834, 1.59319),  # 5
        (661.4054, d6, None),
        (171.3932, 1.1, 1.90265),
        (18.9469, 5.2527, None),
        (-57.6716, 1.0, 1.755),
        (53.7286, 0.4722, None),  # 10
        (34.8478, 3.165, 1.92286),
        (-81.2943, 1.3566, None),
        (-31.9419, 0.9, 1.816),
        (-487.103, d14, None),
        (0.0, 2.0101, None),  # 15
        (45.9039, 2.3316, 1.90265),
        (-163.4046, 0.5, None),
        (33.617, 1.1581, 2.001),
        (19.767, 3.5655, 1.57957),
        (-85.9122, 1.37, None),  # 20
        (-41.3606, 1.0329, 1.95375),
        (1717.1475, d22, None),
        (37.7633, 4.9751, 1.83481),
        (-38.9447, 1.0, 1.90366),
        (-804.1582, 0.1, None),  # 25
        (29.7427, 3.0986, 1.95375),
        (15.4408, 8.8739, 1.4971),
        (-39.9876, 4.09147, None),
        (10338.573, 3.6738, 1.84666),
        (-27.608, 1.0, 1.85135),  # 30
        (31.8891, d31, None),
        (-29.8624, 1.4, 1.85135),
        (-63.8559, 0.1, None),
        (66.4034, 4.5715, 1.68376),
        (-424.4531, d35, None),  # 35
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
lens = build(table, epd=epd, angle=42.9697)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
