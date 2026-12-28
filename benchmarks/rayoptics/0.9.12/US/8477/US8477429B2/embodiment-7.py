"""US8477429B2/embodiment-7: zoom lens, 24 elements, 7.8 to 163.8 mm, f/1.8 to 2.69. RayOptics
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
    1: (7.8, 1.8, 35.19, 0.67, 55.71, 4.85),
    2: (15.6, 1.8, 19.42, 22.16, 31.1, 7.97),
    3: (31.67, 1.8, 9.85, 36.75, 14.03, 10.45),
    4: (113.88, 1.87, 2.77, 51.32, 3.52, 6.39),
    5: (163.8, 2.69, 1.92, 53.43, 6.07, 1.73),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -9.99333e-07, 8.7257e-06, -5.91697e-08, -1.90211e-08, -4.82122e-10, 9.49066e-11, 2.01841e-11, -9.797e-13, -1.38838e-13, 7.34817e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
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
        (5030.0, 4.65, (1.51742, 52.4)),  # 25
        (-36.784, 0.15, None),
        (116.564, 3.44, (1.53172, 48.8)),
        (-93.263, 0.15, None),
        (55.253, 7.77, (1.64769, 33.8)),
        (-32.435, 1.0, (1.80518, 25.4)),  # 30
        (122.046, 35.2, None),
        (97.078, 5.16, (1.53172, 48.8)),
        (-49.782, 1.03, None),
        (-4040.188, 1.0, (1.883, 40.8)),
        (26.349, 6.34, (1.497, 81.5)),  # 35
        (-151.817, 0.2, None),
        (33.929, 6.57, (1.51742, 52.4)),
        (-47.0, 1.0, (1.63555, 22.7)),
        (-35.0, 1.0, (1.834, 37.2)),
        (105.356, 0.65, None),  # 40
        (37.333, 4.3, (1.48749, 70.2)),
        (-159.371, 4.5, None),
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.2)),
        (0.0, 7.5, None),  # 45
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
