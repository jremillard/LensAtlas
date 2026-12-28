"""US8780453B2/embodiment-2: zoom lens, 23 elements, 8 to 184 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24, d45
    1: (8.0, 1.9, 34.51, 0.73, 55.03, 7.14, 3.883556),
    2: (32.48, 1.9, 9.61, 35.81, 15.05, 12.05, 3.883765),
    3: (184.0, 2.8, 1.71, 51.94, 9.67, 1.3, 3.858724),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    13: (73778.2, -4.55264e-06, 1.25381e-05, -2.29691e-07, 8.68114e-09, -2.19772e-09, -6.25554e-11, 1.54902e-11, 1.19225e-12, -1.78164e-13, 4.99158e-15),
}  # fmt: skip


def rows(d12, d21, d24, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-207.12874, 2.2, (1.90366, 31.32)),  # 1
        (1253.7448, 0.22357, None),
        (464.19661, 1.8, (1.84666, 23.78)),
        (157.21405, 0.0, None),
        (157.21405, 17.78833, (1.43875, 94.93)),  # 5
        (-135.66403, 15.28125, None),
        (154.01514, 9.06647, (1.75, 80)),
        (-433.9912, 0.15, None),
        (88.92908, 5.40898, (1.496999, 81.54)),
        (182.47319, 0.15, None),  # 10
        (64.48551, 5.33341, (1.788001, 47.37)),
        (112.46327, d12, None),
        (-4711.01659, 0.7, (1.882997, 40.76)),
        (16.22923, 6.11952, None),
        (178.48903, 8.43733, (1.805181, 25.42)),  # 15
        (-14.69378, 0.7, (1.785896, 44.2)),
        (27.93756, 0.59326, None),
        (22.10241, 5.94868, (1.60342, 38.03)),
        (-70.2076, 2.7732, None),
        (-32.38249, 0.7, (1.834807, 42.71)),  # 20
        (-256.06847, d21, None),
        (-28.30393, 0.7, (1.743198, 49.34)),
        (46.57202, 2.56654, (1.84666, 23.78)),
        (-2634.95643, d24, None),
        (0.0, 1.3, None),  # 25: stop
        (-170.1195, 3.89982, (1.658441, 50.88)),
        (-32.11307, 0.15, None),
        (68.04045, 2.7526, (1.51633, 64.14)),
        (132.29771, 0.15, None),
        (64.1029, 6.71441, (1.51633, 64.14)),  # 30
        (-35.47253, 1.8, (1.834, 37.16)),
        (-185.02472, 36.0, None),
        (36.25477, 6.44145, (1.51633, 64.14)),
        (-75.72963, 1.66628, None),
        (-159.00624, 1.8, (1.834807, 42.71)),  # 35
        (25.94676, 6.27159, (1.517417, 52.43)),
        (-91.03732, 2.5, None),
        (45.40373, 7.46228, (1.48749, 70.23)),
        (-30.76105, 1.8, (1.834, 37.16)),
        (-513.13421, 0.17683, None),  # 40
        (221.3866, 3.34276, (1.518229, 58.9)),
        (-70.71601, 4.5, None),
        (0.0, 30.0, (1.60342, 38.01)),
        (0.0, 16.2, (1.51633, 64.15)),
        (0.0, d45, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
