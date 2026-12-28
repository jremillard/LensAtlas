"""US11768348B2/example-3: zoom lens, 24 elements, 8 to 152.04 mm, f/1.87 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d15, d22, d27, d29
    1: (8.0, 1.87, 34.51, 1.2, 58.5, 4.27, 9.23),
    2: (34.88, 1.87, 8.96, 41.02, 6.42, 11.8, 13.96),
    3: (152.04, 2.5, 2.07, 58.9, 10.87, 2.14, 1.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (111.36, 8.41551e-06, -2.0621e-08, 2.00704e-11, 1.54336e-14, 2.25478e-17),
    28: (-2.16968, -3.76175e-06, 4.78154e-09, -1.40476e-11, 4.88467e-14, -7.47817e-17),
}  # fmt: skip


def rows(d15, d22, d27, d29):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-179.20204, 3.0, (1.78, 35)),  # 1
        (214.45553, 6.25994, None),
        (1145.86122, 2.6, (1.75, 38.7)),
        (534.0874, 8.32163, (1.43875, 94.93)),
        (-202.46792, 0.15, None),  # 5
        (472.92945, 10.07982, (1.43387, 95.1)),
        (-126.91571, 7.61363, None),
        (568.80572, 5.64502, (1.43387, 95.1)),
        (-238.36149, 4.04812, None),
        (-109.04107, 2.4, (1.82, 30)),  # 10
        (-139.92318, 0.15, None),
        (136.36909, 8.51069, (1.59522, 67.74)),
        (-243.13806, 0.42875, None),
        (58.53939, 4.9121, (1.6779, 55.34)),
        (95.5289, d15, None),  # 15
        (312.07186, 1.0, (2.0033, 28.27)),
        (16.51807, 5.3979, None),
        (-36.24253, 5.064, (1.808095, 22.76)),
        (-13.32745, 0.75, (1.882997, 40.76)),
        (75.76826, 0.3, None),  # 20
        (49.44978, 3.29006, (1.808095, 22.76)),
        (-79.37355, d22, None),
        (-73.59175, 0.75, (1.882997, 40.76)),
        (49.16246, 2.86332, (1.808095, 22.76)),
        (-216.35096, 1.39753, None),  # 25
        (-42.72625, 0.75, (1.729157, 54.68)),
        (-152.13691, d27, None),
        (52.74031, 6.03983, (1.696797, 55.53)),
        (-73.07985, d29, None),
        (0.0, 0.15, None),  # 30: stop
        (198.03957, 6.26231, (1.531717, 48.84)),
        (-33.7483, 1.0, (1.95375, 32.32)),
        (-62.99153, 36.2, None),
        (161.58142, 4.45838, (1.48749, 70.23)),
        (-48.29628, 1.06919, None),  # 35
        (-132.43954, 1.0, (1.882997, 40.76)),
        (51.14043, 6.0099, (1.48749, 70.23)),
        (-46.57763, 0.17248, None),
        (51.00506, 7.12662, (1.51633, 64.14)),
        (-31.19093, 1.0, (1.882997, 40.76)),  # 40
        (227.87206, 1.65739, None),
        (35.78375, 5.63723, (1.48749, 70.23)),
        (-545.32525, 4.5, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.14)),  # 45
        (0.0, 7.04, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
