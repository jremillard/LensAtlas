"""US8649105B2/example-4: zoom lens, 12 elements, 5.13 to 5.38 mm, f/3.6 to 3.7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d25
    1: (5.13, 3.6, 33.31, 0.6, 5.23, 13.56, 10.43, 5.13),
    2: (8.34, 4.3, 24.92, 2.52, 2.82, 8.04, 14.5, 6.58),
    3: (48.74, 5.45, 4.55, 15.42, 0.41, 0.19, 23.94, 4.99),
    4: (32.24, 5.04, 6.85, 13.43, 0.65, 0.96, 18.88, 9.29),
    5: (5.38, 3.7, 32.96, 0.45, 4.75, 12.86, 11.06, 5.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.165329, -1.83577e-05, 0.0, 0.0),
    14: (-2.27427, 1.12081e-04, -9.48568e-07, -6.99943e-08),
    15: (48.0045, -4.22357e-05, 0.0, 0.0),
    19: (28.2756, -2.53664e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.213, 1.0, (1.84666, 23.9)),  # 1
        (20.408, 4.2, (1.60311, 60.6)),
        (218.636, 0.1, None),
        (20.336, 3.0, (1.7725, 49.6)),
        (75.668, d5, None),  # 5
        (5123.699, 0.8, (1.84954, 40.1)),
        (5.9, 3.6, None),
        (-11.868, 0.6, (1.883, 40.8)),
        (44.417, 0.1, None),
        (22.111, 1.8, (1.94595, 18)),  # 10
        (-29.636, d11, None),
        (0.0, 8.8, (1.834, 37.2)),
        (0.0, d13, None),
        (9.888, 2.3, (1.55332, 71.7)),
        (-82.783, 1.0, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (11.031, 0.7, (1.84666, 23.9)),
        (7.42, 0.7, None),
        (28.087, 2.0, (1.55332, 71.7)),
        (-7.278, 0.6, (1.7725, 49.6)),  # 20
        (-17.809, 0.35, None),
        (0.0, d22, None),
        (12.719, 2.2, (1.7725, 49.6)),
        (69.647, 0.7, (1.94595, 18)),
        (29.795, d25, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
