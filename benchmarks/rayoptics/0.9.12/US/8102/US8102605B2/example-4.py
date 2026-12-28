"""US8102605B2/example-4: zoom lens, 9 elements, 6.25 to 58.99 mm, f/2.61 to 4.44. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d11, d18, d20
    1: (6.25, 2.61, 29.75, 0.15, 12.11, 6.59, 1.43, 9.11),
    2: (20.35, 3.38, 9.95, 10.26, 2.75, 2.4, 6.71, 13.71),
    3: (58.99, 4.44, 3.46, 19.9, 1.17, 0.55, 20.61, 7.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0670164, -1.70749e-06, -1.06262e-08, -6.47799e-11, 5.68373e-13, 0.0),
    12: (-0.778289, -1.57665e-04, 1.34233e-06, 6.78631e-08, -2.39089e-08, 1.09413e-09),
}  # fmt: skip


def rows(d4, d10, d11, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.539, 0.93, (1.945, 17)),  # 1
        (20.112, 4.6, (1.713, 53.9)),
        (762.482, 2.8, None),
        (70.168, d4, None),
        (-1289.834, 0.8, (1.883, 40.8)),  # 5
        (7.383, 3.05, None),
        (-61.871, 0.7, (1.60311, 60.6)),
        (13.63, 0.5, None),
        (11.219, 1.6, (1.92286, 18.9)),
        (28.193, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (8.564, 3.0, (1.58313, 59.4)),
        (-29.086, 2.05, None),
        (18.675, 0.7, (1.92286, 18.9)),
        (8.227, 1.2, None),  # 15
        (-22.646, 1.8, (1.7725, 49.6)),
        (-13.233, 0.13, None),
        (0.0, d18, None),
        (11.714, 2.9, (1.48749, 70.2)),
        (-934.94, d20, None),  # 20
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.45, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
