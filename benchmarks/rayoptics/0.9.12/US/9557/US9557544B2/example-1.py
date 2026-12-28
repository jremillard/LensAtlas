"""US9557544B2/example-1: zoom lens, 7 elements, 2.22 to 7.6 mm, f/1.44 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14
    1: (2.22, 1.44, 47.5, 13.27, 2.65),
    2: (4.21, 1.9, 22.0, 5.53, 4.87),
    3: (7.6, 2.68, 11.9, 1.67, 8.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.478616, -3.92885e-04, -2.50594e-05, 1.85523e-06, -1.48911e-07),
    9: (0.0, 4.02576e-04, -5.57126e-05, 4.9204e-06, -2.94804e-07),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.633, 0.4, (1.83481, 42.7)),  # 1
        (13.074, 0.94, None),
        (-17.693, 0.4, (1.804, 46.6)),
        (5.773, 1.12, None),
        (8.244, 0.89, (1.95906, 17.5)),  # 5
        (16.752, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (6.326, 2.14, (1.6935, 53.2)),
        (-23.836, 0.18, None),
        (7.338, 1.72, (1.7725, 49.6)),  # 10
        (-50.974, 0.45, (1.84666, 23.9)),
        (3.999, 1.06, None),
        (8.681, 2.18, (1.6968, 55.5)),
        (-10.775, d14, None),
        (0.0, 0.8, (1.51, 60)),  # 15
        (0.0, 1.1, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
