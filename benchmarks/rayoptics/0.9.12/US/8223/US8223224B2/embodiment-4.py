"""US8223224B2/embodiment-4: zoom lens, 29 elements, 4.5 to 63 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 35  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d22, d31, d34, d55
    1: (4.5, 1.9, 50.71, 0.46, 41.55, 11.7, 7.920863),
    2: (16.84, 1.9, 18.09, 31.37, 7.49, 14.85, 7.915952),
    3: (63.0, 2.8, 4.99, 44.52, 8.14, 1.05, 7.933903),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, 1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (0.70596, 5.624e-06, 2.85924e-07, 2.11908e-08, -4.91785e-10, -1.76532e-11, -5.15859e-13, 1.82369e-14, 1.20883e-15, 7.6281e-19, -6.84909e-19),
    13: (-0.956112, -4.67533e-06, 3.56634e-07, -1.30225e-08, 1.77109e-10, 1.4399e-11, 2.02544e-13, 3.29094e-15, -4.26967e-16, -6.21099e-18, 4.21405e-19),
}  # fmt: skip


def rows(d22, d31, d34, d55):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (497.51526, 2.5, (1.7725, 49.5)),  # 1
        (30.61263, 16.06283, None),
        (104.02302, 1.85, (1.7725, 49.5)),
        (66.46715, 9.53815, None),
        (-177.77137, 1.75, (1.7725, 49.5)),  # 5
        (123.10296, 0.15, None),
        (87.67241, 7.83606, (1.80515, 25.5)),
        (-1693.81503, 3.06303, None),
        (-319.31065, 6.48099, (1.603112, 60.64)),
        (-75.14495, 0.15, None),  # 10
        (-331.49625, 7.2699, (1.43875, 94.99)),
        (-70.79058, 1.65, (1.720467, 34.7)),
        (-139.06665, 6.19135, None),
        (151.31074, 1.65, (1.88221, 23.78)),
        (68.24131, 12.2456, (1.43875, 94.99)),  # 15
        (-148.97276, 0.18, None),
        (445.12895, 6.89005, (1.43875, 94.99)),
        (-123.01776, 0.18, None),
        (227.91378, 8.07936, (1.496999, 81.54)),
        (-120.07866, 0.18, None),  # 20
        (90.06935, 8.38412, (1.5924, 68.3)),
        (-300.17372, d22, None),
        (27.96707, 0.75, (1.882997, 40.76)),
        (13.7153, 3.23392, None),
        (84.17301, 0.75, (1.834, 37.16)),  # 25
        (24.09897, 3.74277, None),
        (-28.2188, 5.05011, (1.784723, 25.68)),
        (-10.10793, 0.8, (1.882997, 40.76)),
        (-81.20738, 0.13706, None),
        (48.1919, 2.97928, (1.592701, 35.31)),  # 30
        (-66.90589, d31, None),
        (-27.36425, 0.75, (1.740999, 52.64)),
        (49.29727, 2.27041, (1.808095, 22.76)),
        (-213.94979, d34, None),
        (0.0, 1.4, None),  # 35: stop
        (542.88958, 3.08868, (1.72, 43.69)),
        (-60.67748, 0.15, None),
        (73.99391, 3.9077, (1.639999, 60.07)),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, (1.51633, 64.14)),  # 40
        (-41.37922, 1.0, (1.882997, 40.76)),
        (107.51631, 34.0, None),
        (71.70949, 5.19718, (1.567322, 42.8)),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, (1.882997, 40.76)),  # 45
        (21.68388, 6.16444, (1.51633, 64.14)),
        (-146.96232, 0.2, None),
        (34.21408, 7.74204, (1.51633, 64.14)),
        (-23.32121, 1.0, (1.882997, 40.76)),
        (82.17483, 0.87964, None),  # 50
        (45.55541, 6.21162, (1.51633, 64.14)),
        (-32.18297, 4.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.5168, 64.17)),
        (0.0, d55, None),  # 55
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
