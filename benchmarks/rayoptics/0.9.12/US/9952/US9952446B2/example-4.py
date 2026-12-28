"""US9952446B2/example-4: zoom lens, 14 elements, 10.86 to 86.29 mm, f/1.85 to 2.47. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d20, d23
    1: (10.86, 1.85, 15.44, 2.0, 19.17, 0.97, 7.49),
    2: (50.59, 2.16, 3.39, 16.13, 5.03, 6.59, 1.87),
    3: (86.29, 2.47, 1.99, 19.67, 1.5, 0.99, 7.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-1.13361, 2.98325e-05, 2.10785e-07, 1.95005e-09),
    15: (0.0, 7.27073e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d20, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.22, 5.14, (1.48749, 70.2)),  # 1
        (-146.853, 0.15, None),
        (27.35, 5.05, (1.497, 81.5)),
        (92.976, 3.27, None),
        (36.906, 3.42, (1.48749, 70.2)),  # 5
        (704.212, 1.2, (2.00069, 25.5)),
        (48.594, d7, None),
        (42.924, 0.7, (1.91082, 35.3)),
        (9.395, 4.31, None),
        (-10.577, 0.7, (1.6968, 55.5)),  # 10
        (15.311, 1.49, (1.95906, 17.5)),
        (935.148, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (11.81, 3.76, (1.6935, 53.2)),
        (-41.581, 1.15, None),  # 15
        (10.9, 2.78, (1.48749, 70.2)),
        (312.999, 0.8, (2.00069, 25.5)),
        (8.584, 0.72, None),
        (14.327, 2.2, (1.6516, 58.5)),
        (-30.277, d20, None),  # 20
        (24.627, 1.45, (1.94595, 18)),
        (-43.875, 0.6, (2.001, 29.1)),
        (9.814, d23, None),
        (9.524, 2.1, (1.7725, 49.6)),
        (45.611, 2.3, None),  # 25
        (0.0, 2.34, (1.51633, 64.1)),
        (0.0, 3.23, None),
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
