"""US8018659B2/example-24: zoom lens, 13 elements, 6.05 to 29.959 mm, f/3.66 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d20, d22
    1: (6.05046, 3.6576, 35.8, 0.59947, 9.1302, 9.43961, 2.56981, 4.91232),
    2: (13.53723, 4.6355, 16.0, 5.27803, 4.44018, 4.42137, 7.3536, 5.12296),
    3: (29.95923, 5.9, 7.2, 9.03111, 0.69854, 1.29819, 14.12437, 1.49941),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0658, -4.3392e-06, -5.9564e-07, -1.4972e-08),
    6: (-0.015, -3.5062e-06, -1.7952e-06, 2.2143e-08),
    7: (-0.0527, 8.2245e-05, -7.4191e-07, -2.2285e-08),
    9: (-0.9594, 9.444e-05, 1.6312e-05, -4.265e-08),
    16: (-0.6101, -4.7649e-05, 1.38e-05, -5.9754e-07),
    17: (-0.1855, 3.0502e-05, 1.4902e-05, -7.8633e-07),
    21: (0.0493, -2.1455e-04, 1.6827e-05, -6.3363e-07),
    23: (0.2922, 2.581e-05, -1.7186e-05, 5.9855e-07),
}  # fmt: skip


def rows(d7, d12, d15, d20, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.49, 1.0, (2.14352, 17.77)),  # 1
        (12.9588, 2.5, None),
        (0.0, 10.8, (1.8061, 40.92)),
        (0.0, 0.2, None),
        (18.0459, 3.1, (1.883, 40.76)),  # 5
        (-16.4288, 0.1, (1.63494, 23.22)),
        (-32.5464, d7, None),
        (252.349, 0.5, (1.83481, 42.71)),
        (9.3166, 1.5, None),
        (-12.3324, 0.5, (1.8061, 40.92)),  # 10
        (11.298, 1.4, (1.94595, 17.98)),
        (-441.8492, d12, None),
        (30.1763, 0.8, (1.51633, 64.14)),
        (-28.7546, 0.6, None),
        (0.0, d15, None),  # 15: stop
        (8.3928, 2.5, (1.83481, 42.71)),
        (-70.8081, 0.15, None),
        (10.3484, 1.6, (1.6968, 55.53)),
        (-66.3933, 0.5, (2.00069, 25.46)),
        (5.5866, d20, None),  # 20
        (9.7104, 1.6, (1.5254, 56.25)),
        (345.4467, d22, None),
        (-14.349, 0.6, (2.14352, 17.77)),
        (58.074, 2.2, (1.48749, 70.23)),
        (-7.1885, 0.6, None),  # 25
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.7998, None),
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
