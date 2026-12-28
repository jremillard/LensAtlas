"""US9494775B2/example-2: zoom lens, 14 elements, 12.84 to 62.76 mm, f/2.06 to 4.02. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d25, d27
    1: (12.84, 2.06, 35.53, 0.84, 26.9, 1.87, 1.79, 4.68, 2.7),
    2: (22.91, 3.5, 24.55, 6.97, 13.58, 1.75, 3.32, 4.9, 8.56),
    3: (62.76, 4.02, 10.16, 21.03, 1.02, 1.31, 11.72, 7.88, 14.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.466436, -1.27854e-05, 2.55056e-08, 0.0),
    12: (0.0, 1.21639e-05, 5.09743e-08, 0.0),
    17: (0.0, 1.58326e-05, 4.66063e-07, 3.17918e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    24: (0.0, 3.80735e-05, 1.93897e-06, -1.27122e-08),
    25: (0.0, 1.25889e-05, 1.2602e-06, -9.71616e-09),
}  # fmt: skip


def rows(d3, d9, d16, d21, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.365, 1.1, (1.92286, 18.9)),  # 1
        (34.315, 4.75, (1.7725, 49.6)),
        (457.662, d3, None),
        (1719.36, 0.75, (1.91082, 35.3)),
        (13.856, 6.56, None),  # 5
        (-29.218, 0.62, (1.713, 53.9)),
        (83.172, 0.06, None),
        (39.75, 2.39, (1.95906, 17.5)),
        (-171.518, d9, None),
        (0.0, -0.1, None),  # 10
        (18.439, 3.47, (1.76802, 49.2)),
        (-339.588, 0.1, None),
        (11.794, 3.15, (1.48749, 70.2)),
        (25.029, 0.55, (2.00069, 25.5)),
        (12.538, 4.37, None),  # 15
        (0.0, d16, None),  # 16: stop
        (25.318, 1.8, (1.6935, 53.2)),
        (-390.423, 1.14, None),
        (-17.856, 0.65, (1.80518, 25.4)),
        (-295.01, 3.05, (1.48749, 70.2)),  # 20
        (-15.006, d21, None),
        (1094.585, 2.66, (1.93111, 22.6)),
        (-44.649, 1.83, None),
        (-13.136, 0.7, (1.85135, 40.1)),
        (-27.51, d25, None),  # 25
        (40.0, 3.0, (1.52963, 47.2)),
        (200.0, d27, None),
        (0.0, 1.03, (1.51633, 64.1)),
        (0.0, 3.66, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
