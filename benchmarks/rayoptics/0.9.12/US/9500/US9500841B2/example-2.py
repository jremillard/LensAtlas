"""US9500841B2/example-2: zoom lens, 8 elements, 5.06 to 19.72 mm, f/2.09 to 4.99. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (5.06, 2.09, 41.025, 16.76, 2.52, 4.01, 1.62),
    2: (10.0, 3.34, 20.28, 9.08, 1.61, 13.34, 0.87),
    3: (19.72, 4.99, 10.56, 1.0, 3.1, 20.5, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.698, 3.7522e-05, -3.48678e-08, 0.0),
    2: (0.0, -4.9446e-04, 1.05376e-06, -9.30702e-08),
    8: (0.0, -2.19984e-04, -4.6262e-06, 7.25818e-08),
    9: (0.0, 3.39244e-04, -5.25684e-06, 1.69285e-07),
    15: (0.0, 5.90894e-04, -6.84616e-05, 4.50186e-06),
    16: (0.0, 5.46986e-04, -8.32011e-05, 5.56455e-06),
    18: (0.0, 1.5344e-03, -2.32155e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-17.625, 0.78, (1.6935, 53.21)),  # 1
        (7.46, 1.94, None),
        (0.0, 7.6, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (28.545, 1.17, (1.84666, 23.78)),  # 5
        (474.862, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (7.067, 2.9, (1.497, 81.61)),
        (-18.068, 0.2, None),
        (8.771, 2.15, (1.51633, 64.14)),  # 10
        (-49.927, 0.5, (1.883, 40.76)),
        (5.618, 0.53, None),
        (7.627, 2.02, (1.497, 81.61)),
        (-15.294, d14, None),
        (57.682, 0.5, (1.51633, 64.14)),  # 15
        (6.077, d16, None),
        (83.078, 1.65, (1.6935, 53.21)),
        (-9.0, d18, None),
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
