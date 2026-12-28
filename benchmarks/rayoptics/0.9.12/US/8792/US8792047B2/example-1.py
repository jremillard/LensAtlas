"""US8792047B2/example-1: zoom lens, 13 elements, 4.42 to 210 mm, f/3.5 to 6.69. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.75, 36.13, 9.95, 1.78, 4.83, 9.91),
    2: (14.21, 4.71, 15.25, 16.57, 14.08, 3.01, 4.91, 4.88, 18.3),
    3: (210.0, 6.69, 1.06, 61.72, 1.05, 0.35, 8.04, 25.25, 8.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.270434, -5.69285e-05, -5.23498e-08, -8.93644e-10),
    14: (0.0, 2.46102e-05, 1.7329e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.708, 1.45, (1.91082, 35.3)),  # 1
        (49.795, 5.25, (1.497, 81.5)),
        (-190.397, 0.05, None),
        (41.126, 3.3, (1.497, 81.5)),
        (123.046, d5, None),  # 5
        (179.721, 0.75, (1.83481, 42.7)),
        (8.496, 5.18, None),
        (-31.844, 0.6, (1.7725, 49.6)),
        (31.844, 0.16, None),
        (17.277, 1.95, (1.95906, 17.5)),  # 10
        (59.314, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.093, 2.7, (1.55332, 71.7)),
        (-160.645, 2.04, None),
        (28.628, 0.6, (1.804, 46.6)),  # 15
        (10.527, 0.35, None),
        (15.21, 0.6, (2.001, 29.1)),
        (10.945, 2.4, (1.497, 81.5)),
        (-25.732, 1.07, None),
        (0.0, d20, None),  # 20
        (115.143, 0.7, (1.48749, 70.2)),
        (24.705, d22, None),
        (25.06, 2.2, (1.883, 40.8)),
        (-25.06, 0.5, (2.00069, 25.5)),
        (-2946.068, d25, None),  # 25
        (0.0, 0.8, (1.51633, 64.1)),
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
