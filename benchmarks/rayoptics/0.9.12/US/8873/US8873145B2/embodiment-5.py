"""US8873145B2/embodiment-5: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (14.4899, 3.64002, 40.6139, 17.8887, 1.9261, 5.1462, 14.198321),
    2: (24.2337, 5.30463, None, 6.8686, 8.0386, 5.087, 14.198019),
    3: (40.5299, 5.82412, None, 0.6, 17.2687, 7.0923, 14.197404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.67636e-05, -1.08769e-06, 2.059e-09, 5.71092e-12),
    2: (0.0, -6.58461e-05, 1.43615e-06, -2.43227e-08, -1.20454e-10),
    3: (0.0, -2.73906e-04, 1.42565e-06, 0.0, 0.0),
    4: (0.0, -2.5894e-04, 1.03193e-06, 0.0, 0.0),
    5: (0.0, -6.0554e-05, -6.2321e-08, 0.0, 0.0),
    6: (0.0, 7.90848e-05, -3.33848e-07, 1.47948e-08, -2.49206e-10),
    11: (0.0, -1.28991e-05, -7.72324e-07, 1.14531e-07, -3.33837e-09),
    14: (0.0, -1.67436e-04, -2.0564e-07, 0.0, 0.0),
    15: (0.0, -1.6379e-04, -1.30293e-07, 0.0, 0.0),
    16: (0.0, -2.70902e-05, 2.6575e-07, -1.47941e-09, 4.34252e-12),
    17: (0.0, -3.61225e-05, 1.64099e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (818.9053, 0.8, (1.772, 50)),  # 1
        (9.6631, 3.7564, None),
        (15.4941, 1.7456, (2.0017, 20.6)),
        (23.3204, d4, None),
        (11.0109, 2.3266, (1.69385, 53.1)),  # 5
        (-47.5674, 1.3984, None),
        (0.0, 2.0, None),  # 7: stop
        (80.4909, 0.4, (1.85026, 32.3)),
        (6.8064, 2.7199, (1.497, 81.6)),
        (-14.4315, 0.5, None),  # 10
        (-48.4115, 1.1844, (1.81, 41)),
        (-20.5737, 0.3, (1.48749, 70.4)),
        (51.3925, d13, None),
        (1000.0, 0.6, (1.772, 50)),
        (15.6359, d15, None),  # 15
        (37.0368, 3.6776, (1.854, 40.4)),
        (-52.9767, d17, None),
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
