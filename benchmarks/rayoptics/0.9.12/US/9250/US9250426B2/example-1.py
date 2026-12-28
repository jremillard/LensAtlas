"""US9250426B2/example-1: zoom lens, 17 elements, 4.28 to 168.9 mm, f/1.65 to 5.6. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28
    1: (4.28, 1.65, 35.05, 0.65, 29.6, 8.28, 3.62),
    2: (62.64, 5.13, 2.74, 26.53, 3.73, 3.0, 8.9),
    3: (168.9, 5.6, 1.02, 30.06, 0.2, 11.41, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.38453e-05, -2.40441e-07, 2.40506e-10, -1.16249e-11),
    19: (0.0, 8.67343e-06, -1.80311e-07, 0.0, 0.0),
    24: (0.0, -1.13076e-04, -4.92731e-07, 1.22044e-08, 4.38368e-11),
}  # fmt: skip


def rows(d7, d15, d23, d28):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.262, 1.3, (1.85478, 24.8)),  # 1
        (39.039, 5.29, (1.497, 81.5)),
        (880.122, 0.1, None),
        (41.278, 3.36, (1.497, 81.5)),
        (152.845, 0.1, None),  # 5
        (28.647, 3.25, (1.58694, 71)),
        (69.803, d7, None),
        (88.111, 0.45, (2.001, 29.1)),
        (6.14, 2.9, None),
        (-18.672, 1.42, (1.95796, 17.3)),  # 10
        (-9.198, 0.4, (2.00102, 29.8)),
        (33.629, 0.1, None),
        (16.312, 2.07, (1.95906, 17.5)),
        (-24.89, 0.4, (2.00455, 29.1)),
        (13419.812, d15, None),  # 15
        (0.0, 0.8, None),
        (0.0, 1.5, None),  # 17: stop
        (15.18, 3.04, (1.6935, 53.2)),
        (-1969.691, 0.1, None),
        (24.045, 2.01, (1.49672, 81.5)),  # 20
        (441.654, 0.1, None),
        (32.05, 0.6, (1.98036, 21.9)),
        (18.046, d23, None),
        (31.212, 1.22, (1.55332, 71.7)),
        (-98.288, 0.1, None),  # 25
        (16.868, 0.5, (1.95906, 17.5)),
        (12.489, 2.81, (1.497, 81.5)),
        (-24.06, d28, None),
        (-32.61, 0.5, (1.94026, 35.6)),
        (10.653, 2.02, None),  # 30
        (29.525, 1.07, (1.80897, 22.6)),
        (-26.791, 0.5, None),
        (0.0, 2.2, (1.516, 64.2)),
        (0.0, 3.89, None),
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
