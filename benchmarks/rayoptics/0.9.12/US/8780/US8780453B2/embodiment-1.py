"""US8780453B2/embodiment-1: zoom lens, 25 elements, 8.2 to 164 mm, f/1.8 to 2.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d11, d22, d25, d46
    1: (8.2, 1.8, 33.85, 1.42, 55.23, 4.4, 7.500153),
    2: (33.29, 1.8, 9.38, 37.4, 13.88, 9.77, 7.512846),
    3: (164.0, 2.66, 1.92, 53.8, 5.98, 1.28, 7.522054),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -4.50041e-07, 7.05832e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d22, d25, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-223.45343, 1.8, (1.749505, 35.33)),  # 1
        (194.06538, 7.63289, None),
        (364.95393, 1.8, (1.805181, 25.42)),
        (159.45624, 12.75657, (1.603001, 65.44)),
        (-151.97488, 7.51342, None),  # 5
        (121.54321, 7.78135, (1.496999, 81.54)),
        (-17493.36128, 0.15, None),
        (108.73357, 5.88409, (1.603001, 65.44)),
        (408.5918, 0.15, None),
        (70.43354, 5.76546, (1.75, 80)),  # 10
        (158.45221, d11, None),
        (228.51871, 0.7, (1.882997, 40.76)),
        (16.09375, 5.92575, None),
        (-123.22284, 6.59158, (1.805181, 25.42)),
        (-15.12931, 0.7, (1.754998, 52.32)),  # 15
        (30.6925, 0.68266, None),
        (23.413, 0.0, (1.60342, 38.03)),
        (23.413, 5.61128, (1.60342, 38.03)),
        (-39.63535, 0.87654, None),
        (-24.85315, 0.0, (1.834807, 42.71)),  # 20
        (-24.85315, 0.7, (1.834807, 42.71)),
        (-134.6905, d22, None),
        (-28.31196, 0.7, (1.743198, 49.34)),
        (46.74031, 2.8, (1.84666, 23.78)),
        (-2634.95643, d25, None),  # 25
        (0.0, 1.3, None),  # 26: stop
        (360.02406, 4.37816, (1.658441, 50.88)),
        (-34.89116, 0.15, None),
        (93.08862, 2.19749, (1.51633, 64.14)),
        (-3728.15108, 0.15, None),  # 30
        (89.50375, 5.99606, (1.51633, 64.14)),
        (-32.0796, 1.8, (1.834, 37.16)),
        (-210.90952, 35.2, None),
        (50.75524, 5.87995, (1.51633, 64.14)),
        (-53.479, 1.66628, None),  # 35
        (-77.65579, 1.8, (1.834807, 42.71)),
        (28.9002, 6.25307, (1.517417, 52.43)),
        (-88.44268, 4.16857, None),
        (86.74243, 6.92791, (1.48749, 70.23)),
        (-30.50355, 1.8, (1.834, 37.16)),  # 40
        (-143.17764, 0.17683, None),
        (52.44781, 4.89567, (1.518229, 58.9)),
        (-70.71601, 4.5, None),
        (0.0, 30.0, (1.60342, 38.01)),
        (0.0, 16.2, (1.51633, 64.15)),  # 45
        (0.0, d46, None),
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
