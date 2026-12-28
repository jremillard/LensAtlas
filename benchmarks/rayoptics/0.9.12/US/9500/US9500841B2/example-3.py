"""US9500841B2/example-3: zoom lens, 8 elements, 4.75 to 22.85 mm, f/3.4 to 6.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.75, 3.4, 43.66, 19.28, 3.16, 3.63, 1.5),
    2: (10.43, 5.77, 19.56, 10.21, 1.51, 15.1, 0.74),
    3: (22.85, 6.59, 9.145, 1.0, 4.81, 21.45, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.45485e-04, 2.2195e-06, 0.0),
    2: (0.0, -5.53232e-04, -2.78863e-06, 0.0),
    8: (0.0, -2.34578e-04, -1.46857e-06, 0.0),
    9: (0.0, 2.72565e-04, -1.13653e-06, 3.48499e-08),
    18: (-4.76, 6.2853e-04, -2.04495e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-45.306, 0.73, (1.7432, 49.34)),  # 1
        (6.787, 2.14, None),
        (0.0, 7.5, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (18.439, 1.05, (1.92286, 18.9)),  # 5
        (31.388, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (7.369, 2.31, (1.497, 81.61)),
        (-16.14, 0.2, None),
        (7.301, 2.12, (1.51633, 64.14)),  # 10
        (-29.616, 0.65, (1.883, 40.76)),
        (5.949, 0.76, None),
        (18.829, 1.44, (1.497, 81.61)),
        (-11.625, d14, None),
        (49.027, 0.5, (1.51633, 64.14)),  # 15
        (7.28, d16, None),
        (-30.321, 1.37, (1.58313, 59.38)),
        (-6.5, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
