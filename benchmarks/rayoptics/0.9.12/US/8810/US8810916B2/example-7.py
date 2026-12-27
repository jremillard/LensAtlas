"""US8810916B2/example-7: zoom lens, 10 elements, 8.76 to 59.59 mm, f/4.98 to 6.34. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.76, 4.98, 35.26, 0.32, 9.37, 10.26, 0.63, 5.37),
    2: (22.49, 5.59, None, 7.17, 3.03, 5.35, 6.82, 3.58),
    3: (59.59, 6.34, None, 14.43, 0.53, 0.32, 8.57, 2.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.71509e-06, 0.0, 0.0),
    10: (-8.887, 2.5422e-04, -5.6325e-06, 0.0),
    12: (0.0, -1.78527e-04, 1.25518e-06, 7.99258e-08),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.092, 0.69, (1.92286, 20.88)),  # 1
        (11.685, 2.09, (1.7432, 49.34)),
        (207.393, d3, None),
        (164.069, 0.63, (1.883, 40.76)),
        (6.908, 1.81, None),  # 5
        (-12.196, 0.63, (1.788, 47.37)),
        (5.313, 1.67, (1.84666, 23.78)),
        (40.51, d8, None),
        (0.0, 0.63, None),  # 9: stop
        (14.023, 1.17, (1.58313, 59.38)),  # 10
        (-20.051, d11, None),
        (15.871, 2.89, (1.497, 81.54)),
        (-5.848, 0.63, (1.883, 40.76)),
        (-8.692, d14, None),
        (-38.291, 0.63, (1.92286, 20.88)),  # 15
        (12.287, d16, None),
        (0.0, 0.0, None),
        (37.408, 2.03, (1.75211, 25.05)),
        (-18.946, 15.62, None),
        (0.0, 1.13, (1.51633, 64.14)),  # 20
        (0.0, 1.18, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
