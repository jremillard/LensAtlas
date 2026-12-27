"""US12663622B2/example-5: zoom lens, 18 elements, 16.64 to 28.86 mm, f/4.14 to 5.61. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (16.6403, 4.14052, 53.3628, 22.3901, 3.1934, 8.3106, 15.9008),
    2: (21.1716, 4.76819, None, 15.5696, 2.3055, 8.2756, 23.6383),
    3: (28.8604, 5.6127, None, 6.6595, 1.7003, 11.9317, 29.5125),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.694863, -4.58044e-05, 3.45604e-08, 1.48591e-09, -1.80165e-11, 7.56922e-14, -1.21023e-16),
    4: (-1.0, -1.36862e-05, -2.37671e-07, 1.0427e-08, -1.38773e-10, 7.83286e-13, -1.70391e-15),
    18: (0.0, -5.95627e-05, 1.08609e-07, -3.00988e-09, 5.14408e-11, 0.0, 0.0),
    19: (0.0, -3.42969e-06, -8.15414e-08, -2.42088e-09, 1.33291e-11, -1.09981e-13, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.9285, 1.5, (1.8042, 46.5)),  # 1
        (15.4654, 6.9318, None),
        (21.9649, 3.4, (1.5338, 55.6)),
        (10.4508, 8.5927, None),
        (-47.6665, 1.2, (1.59283, 68.6)),  # 5
        (63.8417, 0.2849, None),
        (32.7217, 4.9584, (1.68897, 32.7)),
        (-70.6574, d8, None),
        (0.0, 1.4, None),  # 9: stop
        (17.0122, 1.5, (1.78037, 49.3)),  # 10
        (7.8484, 0.01, (1.56732, 42.8)),
        (7.8484, 6.5651, (1.70032, 38.2)),
        (-23.6235, 0.6914, None),
        (-18.3178, 0.6, (2.001, 29.1)),
        (15.309, 0.01, (1.56732, 42.8)),  # 15
        (15.309, 3.1447, (1.497, 81.6)),
        (-37.1009, 0.2, None),
        (69.2416, 7.0, (1.55332, 71.7)),
        (-13.9343, 0.2, None),
        (-121.5772, 1.97, (1.81076, 21.2)),  # 20
        (-47.6826, d21, None),
        (57.7031, 4.0235, (1.94595, 18)),
        (-36.4657, 0.01, (1.56732, 42.8)),
        (-36.4657, 0.6, (1.92119, 24)),
        (21.5789, d25, None),  # 25
        (-48.3484, 4.473, (1.497, 81.6)),
        (-14.797, 0.01, (1.56732, 42.8)),
        (-14.797, 1.2, (1.73051, 42.8)),
        (-42.7895, d29, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
