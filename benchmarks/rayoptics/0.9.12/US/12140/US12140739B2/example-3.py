"""Zoom lens, 18 elements, 24.8 to 67.9 mm, f/3.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d26, d30, d32, d34
    1: (7.08571, 2.0, 22.225, 2.386, 10.756, 3.151, 11.755741),
    2: (14.2857, 18.585, 5.535, 3.229, 9.234, 14.573, 18.251601),
    3: (19.4, 26.409, 2.0, 2.0, 9.377, 22.575, 23.912021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.81697e-06, -1.0868e-08, 1.23597e-11, -2.17136e-15),
    20: (0.0, -2.26533e-05, 5.36979e-09, 1.47314e-11, -1.43415e-14),
    26: (0.0, 2.62785e-07, -1.29286e-08, -4.7423e-12, -5.7902e-14),
    31: (0.0, 1.10646e-06, -1.33919e-08, 2.15561e-11, -5.38428e-13),
}  # fmt: skip


def rows(d5, d13, d26, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (800.0, 2.5, 1.84666),  # 1
        (149.2823, 3.0, 1.59319),
        (205.0385, 0.2, None),
        (75.1891, 6.257, 1.816),
        (947.1276, d5, None),  # 5
        (500.0, 2.0, 1.67798),
        (18.8391, 14.459, None),
        (-25.1985, 1.2, 1.59319),
        (-118.4665, 0.2, None),
        (97.8539, 3.812, 1.85),  # 10
        (-61.2035, 1.947, None),
        (-28.1128, 1.2, 1.603),
        (-45.1446, d13, None),
        (0.0, 1.5, None),
        (39.0407, 5.431, 1.7552),  # 15
        (-150.531, 0.2, None),
        (27.2134, 6.774, 1.49782),
        (-75.8975, 1.3, 2.00069),
        (65.0385, 2.024, None),
        (112.8457, 3.574, 1.66755),  # 20
        (-42.5203, 0.29, None),
        (-65.7387, 1.2, 1.85478),
        (18.5, 7.483, 1.49782),
        (-72.54, 3.463, None),
        (94.8511, 5.524, 1.72825),  # 25
        (-33.9997, d26, None),
        (-157.1254, 2.312, 1.94594),
        (-66.1574, 0.2, None),
        (77.0731, 1.2, 1.804),
        (30.184, d30, None),  # 30
        (-20.0, 1.3, 1.9515),
        (-39.9506, d32, None),
        (389.0189, 2.631, 1.84666),
        (-287.6232, d34, None),  # 34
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
lens = build(table, epd=epd, angle=42.55)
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
