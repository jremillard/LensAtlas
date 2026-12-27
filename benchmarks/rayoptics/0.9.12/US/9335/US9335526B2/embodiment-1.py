"""US9335526B2/embodiment-1: zoom lens, 16 elements, 12.42 to 96.503 mm, f/4 to 5.8. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d20, d23, d26
    1: (12.4203, 4.00036, 42.1346, 0.7, 34.8894, 15.7802, 1.6, 4.9748, 17.9172),
    2: (34.6205, 5.00034, None, 17.687, 17.9019, 3.858, 3.8322, 14.6653, 17.937453),
    3: (96.5032, 5.8003, None, 34.5875, 1.0, 2.0198, 6.6347, 13.7024, 18.007352),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.38459e-06, -7.07527e-10, 8.06553e-13, -5.96314e-16),
    4: (0.0, 2.11825e-05, -1.09394e-07, 5.3573e-10, -1.1692e-12),
    15: (0.0, -7.12761e-05, -5.93385e-07, -3.61088e-09, 1.71311e-11),
    18: (0.0, -6.97061e-05, 6.71417e-08, -7.80241e-10, 1.83379e-11),
    23: (0.0, -2.66182e-05, -3.1729e-07, -2.3568e-11, 8.15377e-11),
    24: (0.0, 7.62364e-06, 1.5783e-08, 8.23188e-11, -2.12223e-13),
}  # fmt: skip


def rows(d3, d11, d12, d20, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.267, 1.5, (1.94391, 25.2)),  # 1
        (30.7445, 10.4852, (1.55332, 71.7)),
        (-356.2734, d3, None),
        (-169.4421, 0.1, (1.51358, 51.6)),
        (-649.9874, 1.0, (1.91082, 35.2)),  # 5
        (14.1085, 7.3524, None),
        (-32.0388, 0.6, (1.91082, 35.2)),
        (124.1372, 0.2, None),
        (43.9842, 5.0611, (1.94595, 18)),
        (-47.0572, 0.55, (1.91082, 35.2)),  # 10
        (-105.0859, d11, None),
        (0.0, d12, None),  # 12: stop
        (13.1334, 4.2953, (1.54757, 46.2)),
        (-36.4853, 0.2, None),
        (28.5081, 2.2286, (1.58313, 59.5)),  # 15
        (-33.9442, 0.55, (1.91082, 35.2)),
        (16.1043, 3.9328, None),
        (17.55, 6.1636, (1.58913, 61.3)),
        (-10.0625, 0.5, (1.84666, 23.8)),
        (-15.6722, d20, None),  # 20
        (-49.3811, 2.5976, (1.99537, 20.6)),
        (-11.0269, 0.8, (1.88202, 37.2)),
        (11.676, d23, None),
        (41.8689, 7.239, (1.58913, 61.3)),
        (-19.129, 0.7, (1.98162, 29.5)),  # 25
        (-29.2899, d26, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
