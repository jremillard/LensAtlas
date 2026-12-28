"""US8570663B2/example-2: zoom lens, 13 elements, 4.58 to 149.95 mm, f/1.6 to 5.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d24
    1: (4.58, 1.6, 33.22, 0.5, 28.52, 13.02, 10.2),
    2: (34.85, 4.64, 4.92, 21.03, 7.98, 3.53, 19.69),
    3: (65.14, 5.2, 2.64, 24.82, 4.2, 5.46, 17.76),
    4: (149.95, 5.6, 1.15, 27.52, 1.5, 20.82, 2.4),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    17: (-0.958767, -1.07235e-05, 7.10447e-07, -8.16348e-09, 4.30432e-09, 1.82578e-10, 3.05609e-11),
    18: (-11.4281, -9.28796e-06, 1.99793e-06, 0.0, 0.0, 0.0, 0.0),
    22: (-4.89989, 4.33459e-05, 0.0, -3.18277e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.638, 0.6, (2.001, 29.1)),  # 1
        (28.616, 4.97, (1.59522, 67.7)),
        (168.873, 0.1, None),
        (31.611, 4.04, (1.60311, 60.6)),
        (254.517, 0.1, None),  # 5
        (30.512, 1.78, (1.72916, 54.7)),
        (51.697, d7, None),
        (28.089, 0.5, (2.0033, 28.3)),
        (5.482, 3.37, None),
        (-38.11, 0.45, (1.91082, 35.3)),  # 10
        (19.346, 0.15, None),
        (10.522, 2.02, (1.95906, 17.5)),
        (-54.523, 0.01, None),
        (-54.397, 0.45, (1.883, 40.8)),
        (24.721, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (13.673, 4.34, (1.6935, 53.2)),
        (-29.253, 0.15, None),
        (19.793, 2.27, (1.64769, 33.8)),
        (-1062.997, 0.5, (2.00069, 25.5)),  # 20
        (11.895, d21, None),
        (20.362, 3.3, (1.58313, 59.4)),
        (-11.26, 0.5, (1.84666, 23.8)),
        (-17.899, d24, None),
        (0.0, 3.0, (1.51633, 64.1)),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
