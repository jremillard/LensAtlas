"""US11768348B2/example-10: zoom lens, 29 elements, 8.5 to 1020 mm, f/1.75 to 5.3. RayOptics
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
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d12, d19, d25, d30
    1: (8.5, 1.75, 32.91, 4.15, 291.17, 1.52, 2.99),
    2: (94.2, 1.75, 3.34, 154.42, 108.08, 6.08, 31.25),
    3: (1020.0, 5.3, 0.31, 189.67, 2.0, 1.81, 106.35),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (-2.0, -1.01427e-06, 2.28984e-06, -6.18783e-08, -9.44314e-09, 3.27127e-09, -3.44572e-10, 1.11823e-11, 7.02571e-13, -7.63056e-14, 2.68307e-15, -4.75146e-17, 1.22424e-18, -4.5583e-20, 6.53287e-22),
    21: (77.0304, 9.79642e-08, 2.46498e-07, 1.00468e-08, -7.51804e-10, 2.2017e-11, 6.36514e-13, -6.81118e-14, 1.98322e-15, -1.73758e-17, -2.39938e-19, 4.99918e-21, -2.73292e-23, 6.30137e-25, -8.43867e-27),
    30: (-44.4825, -6.85947e-07, 6.05419e-07, -6.08981e-08, 7.50451e-09, -5.70644e-10, 2.62817e-11, -6.12821e-13, 2.31488e-15, 6.63462e-17, 2.74876e-18, 2.61088e-19, -2.38649e-20, 5.91643e-22, -4.92666e-24),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2942.38402, 6.0, (1.78, 35)),  # 1
        (455.96827, 1.8, None),
        (476.46315, 20.51381, (1.43387, 95.1)),
        (-864.91844, 0.2, None),
        (1443.29044, 9.56692, (1.43387, 95.1)),  # 5
        (-1563.92493, 24.67208, None),
        (368.34148, 18.71387, (1.43387, 95.1)),
        (-2366.35267, 0.25, None),
        (280.76097, 16.54069, (1.43387, 95.1)),
        (1380.19285, 1.49961, None),  # 10
        (181.87517, 16.11602, (1.43875, 94.66)),
        (389.48234, d12, None),
        (-183.19617, 2.2, (2.0033, 28.27)),
        (40.06445, 10.65857, None),
        (-54.78201, 1.45, (1.743198, 49.34)),  # 15
        (54.49115, 10.41345, (1.89286, 20.36)),
        (-52.49079, 2.49318, None),
        (-43.02823, 2.0, (1.75, 38.7)),
        (-220.43662, d19, None),
        (126.27934, 11.06637, (1.729157, 54.68)),  # 20
        (-438.17318, 1.50182, None),
        (206.97718, 9.25264, (1.43875, 94.66)),
        (-338.92315, 0.49893, None),
        (325.12044, 2.6, (1.82, 30)),
        (102.14024, d25, None),  # 25
        (83.90109, 13.38904, (1.59522, 67.74)),
        (-683.57694, 0.5, None),
        (150.11737, 2.5, (1.82, 30)),
        (53.29917, 15.94535, (1.603112, 60.64)),
        (-528.8181, d30, None),  # 30
        (0.0, 4.39326, None),  # 31: stop
        (-371.39305, 1.4, (1.75, 38.7)),
        (33.26689, 1.90955, None),
        (37.07323, 3.77886, (1.92286, 18.9)),
        (92.94545, 4.89016, None),  # 35
        (-50.92272, 1.7, (1.804, 46.53)),
        (-91.80566, 7.51742, None),
        (-105.1169, 1.5, (1.755, 52.32)),
        (29.57304, 5.92896, (1.82, 30)),
        (-958.59817, 5.50025, None),  # 40
        (-1325.04373, 1.5, (1.8919, 37.13)),
        (30.42156, 8.20965, (1.51633, 64.14)),
        (-66.31658, 10.44276, None),
        (-123.25455, 5.01086, (1.517417, 52.43)),
        (-36.95171, 1.39991, None),  # 45
        (151.29827, 1.5, (1.882997, 40.76)),
        (29.21807, 8.11616, (1.48749, 70.23)),
        (-130.14789, 0.2, None),
        (237.73596, 7.86978, (1.517417, 52.43)),
        (-28.38399, 1.5, (1.882997, 40.76)),  # 50
        (-116.54877, 0.2, None),
        (151.2302, 7.79229, (1.539956, 59.46)),
        (-34.31623, 10.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),  # 55
        (0.0, 13.28, None),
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
