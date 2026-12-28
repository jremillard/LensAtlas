"""US9042031B2/example-4: zoom lens, 13 elements, 5.12 to 74.72 mm, f/3.25 to 5.72. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (5.12, 3.25, 33.64, 0.64, 5.0, 16.44, 0.95, 11.81, 6.22, 0.505156),
    2: (17.36, 4.59, 12.58, 9.44, 2.04, 4.96, 12.43, 8.93, 9.1, 0.511195),
    3: (74.72, 5.72, 2.97, 20.64, 1.0, 0.5, 16.89, 13.41, 4.62, 0.506075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-10.1105, -3.26513e-05, 0.0, 0.0),
    7: (-0.155025, -1.81949e-05, 0.0, 0.0),
    16: (-1.59635, 1.11561e-04, 1.67477e-07, -2.76827e-09),
    17: (15.059, 1.46714e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.596, 1.1, (1.84666, 23.8)),  # 1
        (23.031, 3.5, (1.497, 81.5)),
        (625.806, 0.1, None),
        (25.649, 2.2, (1.7725, 49.6)),
        (115.465, d5, None),  # 5
        (105.096, 1.05, (1.864, 40.6)),
        (6.071, 3.5, None),
        (-11.502, 0.6, (1.883, 40.8)),
        (84.927, 0.1, None),
        (21.649, 1.8, (1.94595, 18)),  # 10
        (-29.617, d11, None),
        (0.0, 7.5, (1.834, 37.2)),
        (0.0, 0.8, None),
        (-18.249, 0.6, (1.883, 40.8)),
        (-28.718, d15, None),  # 15
        (9.863, 2.3, (1.55332, 71.7)),
        (-36.227, 1.0, None),
        (0.0, 1.0, None),  # 18: stop
        (10.797, 0.6, (1.84666, 23.8)),
        (7.747, 1.3, None),  # 20
        (78.337, 2.1, (1.48749, 70.2)),
        (-9.415, 0.6, (1.83481, 42.7)),
        (-13.771, d23, None),
        (142.265, 0.7, (1.91082, 35.3)),
        (30.646, d25, None),  # 25
        (15.005, 2.0, (1.48749, 70.2)),
        (-65.156, d27, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 1.6, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
