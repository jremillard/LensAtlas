"""US8477429B2/embodiment-2: zoom lens, 24 elements, 7.81 to 163.92 mm, f/1.92 to 2.69. RayOptics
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
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (7.81, 1.92, 35.17, 0.67, 55.71, 4.85),
    2: (31.69, 1.92, 9.85, 36.75, 14.03, 10.45),
    3: (163.92, 2.69, 1.92, 53.43, 6.07, 1.73),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -9.99333e-07, 8.7257e-06, -5.91697e-08, -1.90211e-08, -4.82122e-10, 9.49066e-11, 2.01841e-11, -9.797e-13, -1.38838e-13, 7.34817e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-200.343, 1.8, (1.72916, 54.7)),  # 1
        (204.613, 5.58, None),
        (413.815, 1.8, (1.80518, 25.4)),
        (101.511, 14.94, (1.43875, 95)),
        (-157.163, 0.15, None),  # 5
        (176.271, 8.28, (1.5924, 68.3)),
        (-344.706, 6.77, None),
        (105.69, 10.62, (1.497, 81.5)),
        (-290.842, 0.15, None),
        (67.523, 6.52, (1.72916, 54.7)),  # 10
        (159.426, d11, None),
        (135.799, 0.7, (1.883, 40.8)),
        (14.159, 6.06, None),
        (-131.436, 6.68, (1.80809, 22.8)),
        (-13.727, 0.7, (1.816, 46.6)),  # 15
        (48.936, 0.16, None),
        (23.757, 5.95, (1.53172, 48.8)),
        (-28.902, 0.26, None),
        (-26.005, 0.7, (1.83481, 42.7)),
        (-258.788, d20, None),  # 20
        (-28.262, 0.7, (1.7432, 49.3)),
        (46.007, 2.8, (1.84666, 23.8)),
        (-1313.7, d23, None),
        (0.0, 1.3, None),  # 24: stop
        (-77.567, 4.36, (1.65844, 50.9)),  # 25
        (-36.724, 0.15, None),
        (223.905, 3.24, (1.53172, 48.8)),
        (-77.122, 0.15, None),
        (53.023, 6.27, (1.48749, 70.2)),
        (-85.875, 1.5, (1.84666, 23.8)),  # 30
        (-302.387, 35.2, None),
        (39.634, 5.26, (1.48749, 70.2)),
        (339.479, 1.03, None),
        (-191.869, 1.0, (1.834, 37.2)),
        (23.823, 7.55, (1.50127, 56.5)),  # 35
        (-48.477, 0.4, None),
        (58.386, 6.07, (1.48749, 70.2)),
        (-51.52, 1.5, None),
        (-32.291, 2.3, (1.63555, 22.7)),
        (-24.071, 1.0, (1.834, 37.2)),  # 40
        (-131.897, 0.65, None),
        (-26963.355, 6.5, (1.51633, 64.1)),
        (-27.684, 4.5, None),
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.2)),  # 45
        (0.0, 7.47, None),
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
    # From surface 43, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[42:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
