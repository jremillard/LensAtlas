"""US9470904B2/example-3: zoom lens, 13 elements, 4.42 to 210 mm, f/2.69 to 6.35. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d24
    1: (4.42, 2.69, 41.56, 0.78, 36.08, 9.8, 2.73, 4.72, 10.01),
    2: (14.23, 3.82, 15.3, 16.6, 13.5, 3.45, 5.61, 4.82, 18.55),
    3: (210.0, 6.35, 1.04, 61.74, 1.05, 0.35, 8.77, 25.3, 8.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.0076261, -9.09797e-05, -3.52936e-07, -4.79796e-09),
    14: (0.0, 2.33477e-05, -4.82626e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (90.789, 1.45, (1.91082, 35.3)),  # 1
        (49.843, 5.51, (1.497, 81.5)),
        (-191.211, 0.1, None),
        (41.143, 3.3, (1.497, 81.5)),
        (123.785, d5, None),  # 5
        (190.357, 0.75, (1.83481, 42.7)),
        (8.502, 5.19, None),
        (-31.911, 0.6, (1.7725, 49.6)),
        (31.911, 0.15, None),
        (17.269, 1.97, (1.95906, 17.5)),  # 10
        (59.201, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.08, 2.7, (1.55332, 71.7)),
        (-154.777, 2.06, None),
        (28.619, 0.6, (1.804, 46.6)),  # 15
        (10.52, 0.35, None),
        (15.233, 0.6, (2.001, 29.1)),
        (10.938, 2.43, (1.497, 81.5)),
        (-25.67, d19, None),
        (116.246, 0.7, (1.48749, 70.2)),  # 20
        (24.656, d21, None),
        (25.059, 2.2, (1.883, 40.8)),
        (-25.059, 0.5, (2.00069, 25.5)),
        (-2889.001, d24, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 25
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
