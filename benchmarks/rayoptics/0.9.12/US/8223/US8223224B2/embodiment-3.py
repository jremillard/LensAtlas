"""US8223224B2/embodiment-3: zoom lens, 28 elements, 5.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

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
    1: (5.5, 1.9, 45.0, 0.46, 35.72, 12.57, 7.905485),
    2: (18.59, 1.9, 16.48, 26.54, 7.58, 14.63, 7.893514),
    3: (63.0, 2.8, 4.99, 38.2, 9.5, 1.05, 7.886027),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (0.838442, 1.46404e-06, 8.93876e-07, 1.34063e-08, -6.79823e-10, -3.07921e-12, -2.80406e-13, -4.86415e-15, 1.04654e-15, -1.19457e-17, -3.21884e-19),
    13: (-4.68364, -1.50551e-06, 5.18349e-07, -4.22288e-09, 3.65391e-10, 5.78921e-12, 3.84546e-13, -6.44557e-15, -2.50678e-16, -4.6375e-18, 2.99364e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (497.51526, 2.5, (1.7725, 49.5)),  # 1
        (31.60427, 12.90281, None),
        (114.69887, 1.85, (1.7725, 49.5)),
        (56.34925, 12.65005, None),
        (-112.62951, 1.75, (1.7725, 49.5)),  # 5
        (-3216.80161, 0.15, None),
        (88.00382, 5.79285, (1.80515, 25.5)),
        (777.8935, 2.01992, None),
        (754.15083, 6.85593, (1.603112, 60.64)),
        (-84.67018, 8.4229, None),  # 10
        (-32750.56153, 9.1904, (1.43875, 94.99)),
        (-57.63256, 1.65, (1.654115, 39.7)),
        (-118.52427, 0.15, None),
        (127.31367, 1.65, (1.88221, 23.78)),
        (61.9399, 9.97858, (1.43875, 94.99)),  # 15
        (-696.60865, 0.18, None),
        (205.3598, 11.70045, (1.496999, 81.54)),
        (-62.51588, 0.18, None),
        (75.35035, 7.92763, (1.5924, 68.3)),
        (-494.3736, d20, None),  # 20
        (32.4937, 0.75, (1.882997, 40.76)),
        (14.14708, 3.99298, None),
        (84.84168, 0.75, (1.834, 37.16)),
        (29.38398, 3.55186, None),
        (-58.96432, 6.0456, (1.784723, 25.68)),  # 25
        (-12.1011, 0.8, (1.882997, 40.76)),
        (-253.65649, 0.13706, None),
        (32.84217, 2.50702, (1.592701, 35.31)),
        (165.60896, d29, None),
        (-27.29709, 0.75, (1.740999, 52.64)),  # 30
        (45.45094, 2.33493, (1.808095, 22.76)),
        (-217.30806, d32, None),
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
        (-32.23088, 4.0, None),  # 50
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
