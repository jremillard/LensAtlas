"""US8018659B2/example-6: zoom lens, 14 elements, 6.064 to 29.954 mm, f/3.96 to 4.9. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d21, d23
    1: (6.0643, 3.9605, 37.3, 0.59281, 8.89327, 5.61102, 3.04769, 5.0789),
    2: (13.52278, 4.0905, 15.7, 5.69004, 3.78953, 5.14474, 2.83493, 5.73353),
    3: (29.95434, 4.9, 7.2, 8.0842, 1.4019, 1.2011, 11.03702, 1.49967),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.0484, 1.4563e-05, -7.6488e-07, 4.4586e-09),
    8: (0.0031, -1.3425e-04, 2.6003e-06, 6.4483e-09),
    9: (-0.0028, 1.004e-04, -2.1816e-06, 9.3935e-09),
    11: (-0.9165, 8.7967e-05, 6.6746e-06, 1.7677e-07),
    16: (-0.6217, 3.4602e-04, 2.3472e-05, 1.9916e-06),
    17: (1.5587, 9.2867e-04, 2.5002e-05, 4.2526e-06),
    22: (-0.5835, -1.171e-04, -3.2496e-06, -6.5599e-07),
    27: (-0.0556, 1.3775e-03, -9.2249e-05, 1.7867e-06),
}  # fmt: skip


def rows(d9, d14, d15, d21, d23):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-819.5878, 0.8, (2.14352, 17.77)),  # 1
        (14.9834, 1.7, None),
        (0.0, 10.5, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (32.6307, 2.3, (1.883, 40.76)),  # 5
        (-34.8939, 0.15, None),
        (24.7787, 2.5, (1.8061, 40.92)),
        (-26.9185, 0.1, (1.63494, 23.22)),
        (-46.7965, d9, None),
        (-82.3288, 0.5, (1.83481, 42.71)),  # 10
        (10.698, 1.2, None),
        (-16.2705, 0.5, (1.816, 46.62)),
        (6.3195, 1.4, (1.92286, 20.88)),
        (35.7854, d14, None),
        (0.0, d15, None),  # 15: stop
        (5.8621, 2.5, (1.83481, 42.71)),
        (-91.4272, 0.15, None),
        (9.279, 1.6, (1.6968, 55.53)),
        (-18.8886, 0.2, (1.63494, 23.22)),
        (-49.2783, 0.5, (2.00069, 25.46)),  # 20
        (4.2057, d21, None),
        (16.6942, 1.6, (1.5254, 56.25)),
        (-27.2535, d23, None),
        (-11.0525, 0.6, (2.14352, 17.77)),
        (-36.9413, 0.15, None),  # 25
        (38.1188, 3.4, (1.48749, 70.23)),
        (-7.0763, 0.7, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.7999, None),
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
