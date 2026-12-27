"""US9285573B2/embodiment-4: zoom lens, 13 elements, 4.645 to 60.998 mm, f/3.24 to 5.89. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25
    1: (4.6449, 3.24252, 42.3856, 0.6275, 18.6962, 3.9936, 2.9427, 0.776174),
    2: (16.7994, 4.33845, None, 10.4291, 6.6413, 7.0403, 6.7, 0.743792),
    3: (60.9984, 5.88945, None, 17.5772, 0.3, 16.8915, 3.0528, 0.746207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -8.58774e-05, 4.93898e-05, -1.93244e-06, 3.10404e-08, -1.96085e-10, 0.0),
    8: (0.0, -6.3234e-04, 3.47251e-05, 3.55755e-06, -3.27972e-07, 2.35443e-08, -6.48041e-10),
    9: (0.0, -1.52455e-04, -1.19476e-06, -6.60745e-07, 1.6532e-07, -7.45618e-09, 1.09719e-10),
    14: (0.0, -1.66766e-04, 9.35994e-05, -3.19597e-05, 5.97e-06, -4.56658e-07, 9.85421e-09),
    15: (0.0, 7.92875e-04, 4.44402e-05, -3.65432e-06, 2.43466e-07, 2.14983e-07, -2.39062e-08),
    22: (0.0, -5.26996e-05, 1.71711e-05, -5.23359e-07, 5.54034e-09, 0.0, 0.0),
    23: (0.0, -2.22035e-05, 1.08471e-05, -2.27154e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.5313, 0.65, (1.84666, 23.8)),  # 1
        (20.6056, 0.01, (1.56732, 42.8)),
        (20.6056, 3.696, (1.497, 81.6)),
        (495.9526, 0.15, None),
        (23.5765, 2.5619, (1.8042, 46.5)),  # 5
        (118.9821, d6, None),
        (-31.3617, 0.3, (1.8047, 41)),
        (5.8908, 3.3908, None),
        (-12.8021, 0.4, (1.772, 50)),
        (325.8828, 0.15, None),  # 10
        (19.1347, 1.1443, (1.94595, 18)),
        (-70.463, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.7266, 3.4248, (1.51845, 70)),
        (-31.2649, 1.371, None),  # 15
        (8.9437, 2.0587, (1.744, 44.7)),
        (-6.2326, 0.01, (1.56732, 42.8)),
        (-6.2326, 0.3, (1.90366, 31.3)),
        (5.566, 1.0931, None),
        (11.2432, 1.1527, (1.497, 81.6)),  # 20
        (65.754, d21, None),
        (14.7406, 1.594, (1.772, 50)),
        (93.1178, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
