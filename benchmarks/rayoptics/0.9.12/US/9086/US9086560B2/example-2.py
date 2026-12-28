"""US9086560B2/example-2: zoom lens, 15 elements, 15.71 to 23.57 mm, f/2.09 to 2.34. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d12, d15, d18, d22, d28, d33
    1: (15.71, 2.09, 39.7, 41.52, 1.0, 14.56, 1.2, 2.88, 1.0, 7.109323),
    2: (19.32, 2.22, 34.0, 21.29, 7.07, 14.99, 4.66, 3.33, 10.83, 7.016921),
    3: (23.57, 2.34, 29.0, 5.02, 9.13, 14.63, 9.33, 2.65, 21.4, 6.909053),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 7.71589e-06, -6.26043e-09, 8.48317e-12, -8.17005e-15, 4.99409e-18, -8.72477e-22, 1.17602e-24, -2.66693e-27, 1.37909e-30),
    3: (0.0, -5.80139e-06, 4.26527e-09, 5.1596e-12, -2.0999e-14, -5.12328e-19, 8.95205e-20, -7.33804e-23, -1.42487e-25, 1.71252e-28),
}  # fmt: skip


def rows(d10, d12, d15, d18, d22, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (545.489, 3.0, (1.51633, 64.1)),  # 1
        (60.029, 12.35, None),
        (156.652, 3.0, (1.7725, 49.6)),
        (27.556, 19.19, None),
        (-36.914, 1.8, (1.59522, 67.7)),  # 5
        (201.069, 6.62, None),
        (-266.353, 2.0, (1.92286, 18.9)),
        (347.12, 0.3, None),
        (210.26, 7.55, (1.72047, 34.7)),
        (-42.892, d10, None),  # 10
        (106.207, 3.49, (1.48749, 70.2)),
        (-4185.435, d12, None),
        (74.561, 3.97, (1.76182, 26.5)),
        (4474.99, 16.01, None),
        (0.0, d15, None),  # 15
        (237.197, 5.34, (1.51633, 64.1)),
        (-26.786, 3.06, (1.883, 40.8)),
        (-40.11, d18, None),
        (0.0, 0.69, None),  # 19: stop
        (-75.983, 1.3, (1.85026, 32.3)),  # 20
        (23.251, 6.37, (1.51633, 64.1)),
        (-37.163, d22, None),
        (-22.979, 1.5, (1.85026, 32.3)),
        (216.614, 0.3, None),
        (140.186, 5.86, (1.51633, 64.1)),  # 25
        (-31.193, 1.84, None),
        (-283.515, 7.0, (1.43875, 94.9)),
        (-27.977, d28, None),
        (77.314, 5.3, (1.80809, 22.8)),
        (-302.74, 2.75, None),  # 30
        (0.0, 37.84, (1.51633, 64.1)),
        (0.0, 19.5, (1.80518, 25.4)),
        (0.0, d33, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
