"""US8223224B2/embodiment-5: zoom lens, 28 elements, 4.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d53
    1: (4.5, 1.9, 50.71, 0.46, 41.78, 11.7, 7.901881),
    2: (16.84, 1.9, 18.09, 31.37, 7.72, 14.85, 7.897578),
    3: (63.0, 2.8, 4.99, 44.52, 8.37, 1.05, 7.919529),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (1.61926, 7.4998e-07, 7.96782e-07, 2.00124e-08, -3.85942e-10, -7.82206e-12, -3.18824e-13, -1.07535e-14, 1.0135e-15, -3.9581e-18, -2.49582e-19),
    13: (-6.65231, -5.73996e-07, 5.3518e-07, -7.41271e-09, 1.80713e-10, 1.03417e-11, 3.58825e-13, -6.97674e-15, -3.03554e-16, -5.40354e-18, 3.02485e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (497.51526, 2.5, (1.7725, 49.5)),  # 1
        (32.18618, 15.47749, None),
        (123.94714, 1.85, (1.7725, 49.5)),
        (61.0117, 11.64275, None),
        (-106.87289, 1.75, (1.7725, 49.5)),  # 5
        (289.9187, 0.15, None),
        (87.59834, 5.94049, (1.80515, 25.5)),
        (700.95918, 2.59125, None),
        (-18117.95838, 7.18554, (1.603112, 60.64)),
        (-78.40394, 6.79855, None),  # 10
        (460.49852, 9.20985, (1.43875, 94.99)),
        (-58.50397, 1.65, (1.720467, 34.7)),
        (-143.61723, 0.15, None),
        (120.54939, 1.65, (1.87, 29.3)),
        (61.42095, 11.69187, (1.43875, 94.99)),  # 15
        (-247.32077, 0.18, None),
        (235.0289, 11.40898, (1.496999, 81.54)),
        (-70.82646, 0.18, None),
        (85.2787, 9.25009, (1.5924, 68.3)),
        (-214.09308, d20, None),  # 20
        (27.95513, 0.75, (1.882997, 40.76)),
        (13.40188, 3.66688, None),
        (153.29153, 0.75, (1.834, 37.16)),
        (27.2611, 3.65856, None),
        (-30.18504, 5.09509, (1.784723, 25.68)),  # 25
        (-10.46929, 0.8, (1.882997, 40.76)),
        (-59.79397, 0.13706, None),
        (42.67963, 2.39861, (1.592701, 35.31)),
        (-162.02963, d29, None),
        (-26.78828, 0.75, (1.740999, 52.64)),  # 30
        (52.99042, 2.23891, (1.808095, 22.76)),
        (-182.56812, d32, None),
        (0.0, 1.4, None),  # 33: stop
        (542.88958, 3.08868, (1.72, 43.69)),
        (-60.67748, 0.15, None),  # 35
        (73.99391, 3.9077, (1.639999, 60.07)),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, (1.51633, 64.14)),
        (-41.37922, 1.0, (1.882997, 40.76)),
        (107.51631, 34.0, None),  # 40
        (71.70949, 5.19718, (1.567322, 42.8)),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, (1.882997, 40.76)),
        (21.68388, 6.16444, (1.51633, 64.14)),
        (-146.96232, 0.2, None),  # 45
        (34.21408, 7.74204, (1.51633, 64.14)),
        (-23.32121, 1.0, (1.882997, 40.76)),
        (82.17483, 0.87964, None),
        (45.55541, 6.21162, (1.51633, 64.14)),
        (-32.21255, 4.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.5168, 64.17)),
        (0.0, d53, None),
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
