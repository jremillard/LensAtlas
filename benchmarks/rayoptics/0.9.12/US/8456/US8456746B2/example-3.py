"""US8456746B2/example-3: zoom lens, 23 elements, 8.2 to 164 mm, f/1.8 to 2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (8.2, 1.8, 33.85, 1.01, 55.23, 4.4),
    2: (164.0, 2.66, 1.92, 53.39, 5.98, 1.28),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-250.166, 1.8, (1.7495, 35.3)),  # 1
        (260.314, 4.05, None),
        (634.876, 1.8, (1.80518, 25.4)),
        (115.683, 16.59, (1.603, 65.4)),
        (-165.307, 7.57, None),  # 5
        (135.131, 7.29, (1.497, 81.5)),
        (-3076.056, 0.15, None),
        (103.281, 6.83, (1.603, 65.4)),
        (634.581, 0.15, None),
        (71.073, 5.64, (1.7725, 49.6)),  # 10
        (158.452, d11, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.094, 5.93, None),
        (-123.223, 6.59, (1.80518, 25.4)),
        (-15.129, 0.7, (1.755, 52.3)),  # 15
        (30.692, 0.68, None),
        (23.413, 5.61, (1.60342, 38)),
        (-39.635, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),
        (-134.691, d20, None),  # 20
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d23, None),
        (0.0, 1.3, None),  # 24: stop
        (260.557, 5.08, (1.65844, 50.9)),  # 25
        (-47.039, 0.15, None),
        (2625.907, 6.19, (1.51633, 64.1)),
        (-26.855, 1.8, (1.834, 37.2)),
        (-52.511, 0.15, None),
        (227.831, 2.84, (1.51633, 64.1)),  # 30
        (-207.054, 35.2, None),
        (31.737, 7.87, (1.51633, 64.1)),
        (-79.357, 0.5, None),
        (-126.943, 1.8, (1.883, 40.8)),
        (26.148, 8.93, (1.51742, 52.4)),  # 35
        (-59.29, 0.15, None),
        (63.752, 6.37, (1.48749, 70.2)),
        (-32.186, 1.8, (1.883, 40.8)),
        (886.761, 0.15, None),
        (51.628, 3.76, (1.51823, 58.9)),  # 40
        (-144.464, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 7.65, None),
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
