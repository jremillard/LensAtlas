"""US8970967B2/example-5: zoom lens, 18 elements, 27.8 to 37.52 mm, f/3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d11, d13, d21
    1: (27.8, 3.09, 36.03, 6.2, 40.9, 1.0),
    2: (32.37, 3.09, 32.0, 4.78, 24.91, 18.41),
    3: (37.52, 3.09, 28.32, 6.47, 5.8, 35.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (2.10686, 1.84233e-06, 1.0518e-09, -8.72578e-13, 1.46748e-15),
    21: (-0.516483, 1.07258e-07, -2.77166e-10, 1.00316e-12, -1.13015e-15),
}  # fmt: skip


def rows(d11, d13, d21):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.284, 2.2, (1.83481, 42.7)),  # 1
        (36.183, 0.1, (1.67271, 16.7)),
        (31.927, 9.96, None),
        (74.154, 3.5, (1.53, 55.8)),
        (40.0, 16.74, None),  # 5
        (-61.892, 5.0, (1.56907, 71.3)),
        (86.644, 8.27, None),
        (76.994, 9.11, (1.72, 50.2)),
        (-108.106, 1.0, None),
        (47.788, 3.0, (1.6935, 53.2)),  # 10
        (36.647, d11, None),
        (77.694, 4.94, (1.713, 53.9)),
        (122.709, d13, None),
        (1375.861, 5.0, (1.84666, 23.8)),
        (-210.204, 5.1, None),  # 15
        (-56.361, 5.0, (1.738, 32.3)),
        (85.513, 0.15, None),
        (77.048, 5.18, (1.6779, 55.3)),
        (-144.069, 1.13, None),
        (711.698, 5.0, (1.6779, 54.9)),  # 20
        (-65.049, d21, None),
        (0.0, 11.37, None),  # 22: stop
        (44.257, 6.52, (1.76182, 26.5)),
        (-40.514, 0.3, None),
        (-38.38, 3.84, (1.834, 37.2)),  # 25
        (30.139, 22.9, None),
        (-326.658, 11.26, (1.497, 81.5)),
        (-29.62, 1.64, None),
        (-35.248, 2.81, (1.8, 29.8)),
        (-70.402, 0.44, None),  # 30
        (399.935, 9.24, (1.497, 81.5)),
        (-54.906, 0.15, None),
        (77.789, 2.2, (1.8, 29.8)),
        (39.914, 9.85, (1.56907, 71.3)),
        (569.583, 6.2, None),  # 35
        (0.0, 50.0, (1.51633, 64.1)),
        (0.0, 0.0, None),
        (0.0, 36.0, (1.6968, 55.5)),
        (0.0, 1.73, None),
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
