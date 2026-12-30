"""Zoom lens, 15 elements, 14 to 100 mm, f/3.6 to 5.7. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d22, d25, d29
    1: (3.88889, 1.416, 20.604, 8.209, 3.68, 0.916, 1.076),
    2: (7.47951, 12.773, 9.508, 8.158, 3.732, 14.482, 1.056),
    3: (17.5439, 24.705, 1.97, 9.517, 2.373, 19.948, 0.991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 9.1577e-07, -2.01406e-07, -4.84394e-09),
    11: (0.0, -5.00636e-05, -3.22182e-07, -6.52489e-09),
    16: (0.0, -3.91008e-05, -2.99751e-08, 2.32568e-09),
    17: (0.0, 2.48704e-05, 2.47912e-07, 1.66315e-09),
    21: (0.0, -7.22289e-05, -1.94517e-06, 0.0),
    22: (0.0, -6.45725e-05, -1.84095e-06, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (49.692, 1.8, 1.84666),  # 1
        (33.275, 6.163, 1.497),
        (338.133, 0.3, None),
        (33.43, 4.469, 1.6968),
        (121.392, d5, None),  # 5
        (900.526, 1.2, 1.91082),
        (9.533, 4.966, None),
        (376.111, 0.8, 1.7725),
        (28.891, 0.602, None),
        (28.693, 2.799, 1.84666),  # 10
        (-64.608, 1.0, None),
        (-39.469, 0.8, 1.83481),
        (26.388, 1.835, 1.84666),
        (0.0, d14, None),
        (0.0, 0.93, None),  # 15
        (10.722, 3.391, 1.73077),
        (-91.497, 2.011, None),
        (-107.198, 1.143, 1.90366),
        (7.485, 4.661, 1.497),
        (-31.084, d20, None),  # 20
        (33.824, 2.923, 1.58313),
        (-45.302, d22, None),
        (-68.702, 1.0, 1.8042),
        (61.291, 1.094, 1.78472),
        (75.683, d25, None),  # 25
        (7769.088, 1.159, 1.83481),
        (-331.545, 11.25, None),
        (0.0, 4.2, 1.5168),
        (0.0, d29, None),  # 29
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
lens = build(table, epd=epd, angle=37.686)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.12)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.173)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
