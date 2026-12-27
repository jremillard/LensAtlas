"""US8064144B2/table-7: zoom lens, 12 elements, 4.753 to 82.525 mm, f/2.92 to 4.67. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7532, 2.91537, 38.5791, 0.6, 30.3595, 6.9274, 5.6506, 0.881066),
    2: (33.0062, 3.36011, None, 25.8935, 3.6537, 4.6762, 11.658, 0.877802),
    3: (82.525, 4.67079, None, 31.8378, 2.1, 21.2415, 3.4581, 0.90556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.14154e-05, -3.77234e-07, 4.7417e-09, -4.4372e-11),
    16: (0.0, -1.9135e-04, -2.30283e-06, -1.2314e-07, 2.392e-09),
    19: (0.0, -6.46229e-05, 1.80827e-06, -2.76706e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.40168, 1.15, (2.2, 24)),  # 1
        (32.7321, 4.6056, (1.497, 81.6)),
        (1811.82817, 0.15, None),
        (29.28012, 3.2545, (1.77209, 45.3)),
        (73.51295, d5, None),  # 5
        (23.77851, 0.7, (2.2, 24)),
        (9.42084, 4.4, None),
        (-22.78173, 0.8, (1.725, 54)),
        (13.93477, 1.725, None),
        (16.62157, 2.1499, (1.92286, 20.9)),  # 10
        (-62.38542, 0.45, (1.725, 54)),
        (60.02022, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.88082, 1.6568, (1.81328, 37.1)),
        (227.60274, 0.9343, None),  # 15
        (9.98408, 2.1364, (1.73182, 52.5)),
        (-10.72168, 0.45, (1.82217, 27.4)),
        (5.7729, d18, None),
        (12.46093, 2.5, (1.4919, 69.9)),
        (-13.24787, 0.45, (1.847, 23.8)),  # 20
        (-20.44955, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
