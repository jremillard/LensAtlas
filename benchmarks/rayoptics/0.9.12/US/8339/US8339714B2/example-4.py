"""US8339714B2/example-4: zoom lens, 14 elements, 12.24 to 81.99 mm, f/4.04 to 5.76. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d11, d17, d20
    1: (12.24, 4.04, 44.455, 0.8, 32.98, 24.0, 1.8, 3.14),
    2: (30.0, 4.98, None, 17.09, 16.69, 10.09, 4.63, 14.22),
    3: (81.99, 5.76, None, 32.78, 1.0, 1.01, 14.17, 13.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 5.66744e-08, -1.13783e-08, 9.08541e-10, -6.23873e-12, 1.37746e-14),
    10: (0.0, -1.26421e-05, -5.69417e-08, 1.14139e-09, -8.18677e-12, 1.66328e-14),
    12: (0.0, -2.67354e-05, 3.67269e-07, -6.65269e-09, 5.50236e-11, -1.54305e-13),
    13: (0.0, 2.06837e-05, 5.53783e-07, -9.88399e-09, 8.14377e-11, -2.27579e-13),
    17: (0.0, 1.78718e-05, -3.57782e-07, 7.19229e-09, -5.40603e-11, 0.0),
    20: (0.0, -4.67726e-06, 3.78195e-07, -1.15641e-08, 7.88096e-11, 0.0),
    21: (0.0, 1.83991e-06, 2.19003e-07, -3.50794e-09, 4.37525e-11, -2.07999e-13),
    22: (0.0, 3.44691e-05, 7.33532e-08, 1.00896e-09, 6.33402e-12, -8.66586e-14),
}  # fmt: skip


def rows(d3, d10, d11, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.076, 1.4, (1.84666, 23.78)),  # 1
        (35.547, 6.68, (1.804, 46.57)),
        (170.821, d3, None),
        (107.113, 1.2, (1.883, 40.76)),
        (14.0, 8.48, None),  # 5
        (-68.521, 1.1, (1.883, 40.76)),
        (20.873, 5.8, (1.84666, 23.78)),
        (-99.606, 0.1, None),
        (551.574, 2.8, (1.7331, 48.9)),
        (2584.679, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (16.97, 5.07, (1.497, 81.54)),
        (-44.281, 0.33, None),
        (21.45, 3.67, (1.51633, 64.14)),
        (-161.75, 1.8, (1.883, 40.76)),  # 15
        (11.765, 6.3, (1.497, 81.54)),
        (-21.113, d17, None),
        (-392.081, 2.4, (1.84666, 23.78)),
        (-17.145, 1.0, (1.76802, 49.24)),
        (13.049, d20, None),  # 20
        (21.911, 7.24, (1.58913, 61.25)),
        (-16.189, 0.1, None),
        (-22.665, 1.6, (1.91082, 35.25)),
        (109.965, 13.7, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 0.8, None),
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
