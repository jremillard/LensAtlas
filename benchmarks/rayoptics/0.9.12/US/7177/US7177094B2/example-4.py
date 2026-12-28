"""US7177094B2/example-4: zoom lens, 9 elements, 6.01 to 14.495 mm, f/2.82 to 4.34. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d17
    1: (6.01024, 2.8184, 32.6, 14.61596, 1.39873, 5.91073),
    2: (9.33049, 3.5212, 21.6, 7.52861, 7.9116, 6.48903),
    3: (14.4949, 4.3375, 13.9, 1.49916, 7.03236, 13.39408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.8088e-04, 2.6396e-06, -4.8363e-07, 9.0705e-09),
    10: (0.0, -3.1977e-04, -2.1006e-06, -7.1881e-07, 0.0),
    18: (0.0, -2.6755e-04, 3.6472e-06, -2.1043e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.3735, 1.2, (1.7859, 44.2)),  # 1
        (8.8056, 2.9, None),
        (0.0, 12.5, (1.7859, 44.2)),
        (0.0, 0.3, None),
        (91.508, 0.9, (1.8061, 40.92)),  # 5
        (6.494, 0.14, None),
        (7.2843, 2.2, (1.74, 28.3)),
        (146.5397, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (5.1758, 2.5, (1.7432, 49.34)),  # 10
        (9.0, 0.7, (1.84666, 23.78)),
        (4.6154, 0.93, None),
        (17.8685, 1.5, (1.72916, 54.68)),
        (-34.0913, d14, None),
        (10.188, 1.96, (1.7725, 49.6)),  # 15
        (-50.0, 0.7, (1.6727, 32.1)),
        (10.2079, d17, None),
        (23.9392, 1.8, (1.58313, 59.38)),
        (-44.7453, 0.66, None),
        (0.0, 1.44, (1.54771, 62.84)),  # 20
        (0.0, 0.8, None),
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, 1.3599, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
