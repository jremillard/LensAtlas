"""US8018660B2/example-1: zoom lens, 11 elements, 4.22 to 62.17 mm, f/1.85 to 3.2. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.22, 1.85, 28.06, 0.65, 19.88, 6.2, 6.15),
    2: (27.15, 2.96, 4.74, 16.3, 4.23, 2.36, 9.99),
    3: (62.17, 3.2, 2.07, 19.73, 0.8, 8.3, 4.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.216457, -2.58526e-05, -1.06474e-06, 3.81986e-08, -8.07093e-10),
    13: (0.0, 1.85304e-04, -5.42864e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.308, 1.15, (1.84666, 23.9)),  # 1
        (20.841, 4.3, (1.60311, 60.6)),
        (0.0, 0.2, None),
        (19.937, 2.6, (1.6968, 55.5)),
        (55.328, d5, None),  # 5
        (36.632, 0.6, (1.883, 40.8)),
        (4.951, 2.24, None),
        (-22.767, 0.6, (1.7725, 49.6)),
        (12.886, 0.54, None),
        (9.947, 1.4, (1.92286, 18.9)),  # 10
        (42.747, d11, None),
        (10.73, 2.55, (1.58313, 59.4)),
        (-37.223, 1.4, None),
        (0.0, 2.3, None),  # 14: stop
        (76.986, 0.6, (1.76182, 26.5)),  # 15
        (9.6, 0.22, None),
        (12.605, 2.0, (1.48749, 70.2)),
        (-23.245, d18, None),
        (15.256, 1.8, (1.7725, 49.6)),
        (-19.828, 0.55, (1.92286, 18.9)),  # 20
        (-50.464, d21, None),
        (0.0, 1.5, (1.51633, 64.1)),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
