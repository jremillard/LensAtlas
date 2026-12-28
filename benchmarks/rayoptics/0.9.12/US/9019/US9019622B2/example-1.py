"""US9019622B2/example-1: zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.91 to 6.08. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24, d28
    1: (4.4075, 2.90944, 44.164, 0.90008, 34.0504, 7.45633, 5.72394, 0.52972),
    2: (15.7, 3.97722, 14.39427, 21.69449, 12.025, 7.9162, 15.19647, 0.528578),
    3: (47.60001, 4.78754, 4.83335, 43.46347, 5.16835, 6.0854, 23.65638, 0.527087),
    4: (176.30006, 6.08031, 1.29114, 57.97994, 1.84997, 34.64074, 3.03952, 0.527383),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.8371, 3.31498e-05, -1.97146e-06, 0.0),
    16: (0.0, 5.40906e-05, -2.86274e-06, 1.60868e-08),
}  # fmt: skip


def rows(d5, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.9288, 1.8, (1.91082, 35.25)),  # 1
        (47.9825, 6.0, (1.437, 95)),
        (-221.3615, 0.2, None),
        (42.5678, 3.8, (1.49782, 82.57)),
        (176.2978, d5, None),  # 5
        (281.2471, 1.1, (1.90265, 35.73)),
        (8.5375, 4.35, None),
        (-47.3993, 0.9, (1.788, 47.35)),
        (22.7834, 0.2, None),
        (14.2653, 4.6, (1.80518, 25.45)),  # 10
        (-19.6976, 0.6, None),
        (-15.7768, 0.8, (1.7725, 49.62)),
        (87.9533, d13, None),
        (0.0, 0.75, None),  # 14: stop
        (10.0167, 2.4, (1.59201, 67.05)),  # 15
        (-52.0434, 0.2, None),
        (8.6454, 2.4, (1.49782, 82.57)),
        (82.1508, 1.0, (1.834, 37.18)),
        (6.7178, 1.1, None),
        (113.4489, 1.5, (1.49782, 82.57)),  # 20
        (-25.2898, d21, None),
        (16.3759, 1.8, (1.58913, 61.22)),
        (-182.2597, 0.8, (1.80518, 25.45)),
        (65.6111, d24, None),
        (0.0, 0.21, (1.5168, 63.88)),  # 25
        (0.0, 0.39, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d28, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
