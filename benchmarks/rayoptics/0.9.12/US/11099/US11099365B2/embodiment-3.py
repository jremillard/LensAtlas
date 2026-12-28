"""US11099365B2/embodiment-3: zoom lens, 20 elements, 17.51 to 169.77 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d26, d29, d34
    1: (17.51, 3.61, 36.33, 0.46, 68.41, 30.55, 1.99, 4.49, 1.9),
    2: (83.09, 3.6, 10.1, 47.3, 21.57, 4.89, 12.17, 18.86, 3.02),
    3: (169.77, 3.61, 4.98, 67.37, 1.49, 5.2, 17.41, 12.28, 4.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (271.516, 1.90789e-05, -7.102e-08, 1.62327e-10),
    11: (-126.376, 2.6874e-05, -1.02545e-07, 2.23887e-10),
    17: (-1.97125, 3.75039e-06, 1.24225e-09, 8.31605e-13),
    18: (-13900.7, 3.84679e-06, 2.17981e-09, -1.62829e-12),
}  # fmt: skip


def rows(d7, d15, d16, d26, d29, d34):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (358.132, 2.54, (1.83481, 42.7)),  # 1
        (75.229, 9.82, (1.497, 81.5)),
        (-3345.549, 0.2, None),
        (155.669, 3.67, (1.497, 81.5)),
        (545.97, 0.2, None),  # 5
        (80.662, 8.04, (1.59522, 67.7)),
        (-2158.076, d7, None),
        (565.53, 1.51, (1.883, 40.8)),
        (26.962, 5.94, None),
        (-304.19, 1.24, (1.58313, 59.5)),  # 10
        (118.387, 6.9, None),
        (-30.541, 1.21, (1.59522, 67.7)),
        (221.164, 0.2, None),
        (110.294, 4.34, (1.85896, 22.7)),
        (-79.426, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (40.119, 5.38, (1.58313, 59.4)),
        (-1388.081, 10.88, None),
        (80.552, 1.29, (2.001, 29.1)),
        (35.47, 0.2, None),  # 20
        (36.883, 2.55, (1.95906, 17.5)),
        (37.191, 8.73, (1.497, 81.5)),
        (-57.004, 0.48, None),
        (43.989, 1.24, (2.00069, 25.5)),
        (27.051, 7.32, (1.71999, 50.2)),  # 25
        (-733.72, d26, None),
        (404.748, 2.75, (1.95906, 17.5)),
        (-47.55, 0.83, (1.90043, 37.4)),
        (26.196, d29, None),
        (378.451, 3.88, (1.497, 81.5)),  # 30
        (-38.907, 0.83, None),
        (-29.469, 3.88, (1.497, 81.5)),
        (-18.83, 1.16, (1.883, 40.8)),
        (-32.311, d34, None),
        (-36.809, 3.49, (1.497, 81.5)),  # 35
        (-24.158, 36.15, None),
        (0.0, 3.42, (1.51633, 64.1)),
        (0.0, 2.0, None),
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
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
