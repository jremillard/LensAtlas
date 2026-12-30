"""Zoom lens, 10 elements, 6.3999 to 24.0635 mm, f/3.64069 to 6.10093. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d12, d15, d19, d25
    1: (1.75788, 0.5, 9.3334, 4.4329, 0.8005, 2.609918),
    2: (3.10735, 5.4527, 4.3806, 2.9745, 2.259, 2.619825),
    3: (3.94423, 9.3334, 0.5, 1.6, 3.6335, 2.609727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -6.96141e-05, 2.09017e-07, -5.37812e-09, -5.90342e-10, 0.0),
    6: (0.0, 0.000112338, 1.03355e-06, -5.30511e-08, 2.48002e-10, 0.0),
    10: (0.0, -0.00072632, 3.8756e-06, -1.14077e-06, 4.57706e-08, 0.0),
    13: (-0.144129, 0.000258044, 3.9579e-06, 4.42311e-06, -2.82711e-07, 2.75522e-08),
    14: (0.0, 0.000665022, 3.459e-05, -1.46423e-06, 4.79384e-07, 0.0),
    18: (0.0, -0.000640259, 5.15963e-05, -7.67678e-06, 0.0, 0.0),
    19: (0.0, 0.00235809, 0.000170471, 2.48873e-06, 1.01885e-07, 0.0),
    22: (0.0, -5.53647e-05, 6.84823e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (154.1464, 0.52, 1.92286),  # 1
        (18.0762, 1.4245, None),
        (0.0, 8.7909, 1.84666),
        (0.0, 0.3, None),
        (11.6286, 3.2295, 1.52996),  # 5
        (-16.5667, d6, None),
        (-18.0479, 0.5, 1.83481),
        (9.6338, 0.8376, None),
        (-79.911, 0.6, 1.52996),
        (7.0019, 0.2817, None),  # 10
        (9.8284, 0.8995, 1.94595),
        (23.9122, d12, None),
        (5.9463, 1.2, 1.52996),
        (17.7468, 0.7, None),
        (0.0, d15, None),  # 15
        (4.6952, 2.6735, 1.497),
        (-49.7458, 0.4, None),
        (20.6889, 0.4, 1.58387),
        (10.2932, d19, None),
        (-5565.5051, 0.43, 1.92286),  # 20
        (7.8057, 2.18, None),
        (8.6005, 1.2939, 1.52996),
        (42.7501, 4.652, None),
        (0.0, 0.8, 1.5168),
        (0.0, d25, None),  # 25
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
lens = build(table, epd=epd, angle=34.3798)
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
