"""US7830616B2/example-6: zoom lens, 6 elements, 6.52 to 24.57 mm, f/3 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.52, 3.0, 34.0, 11.14, 3.73, 2.96),
    2: (12.66, 4.4, None, 4.14, 9.59, 2.42),
    3: (24.57, 7.0, None, 0.51, 19.82, 1.49),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.08, -8.3013e-05, -4.2461e-06),
    11: (0.0, 8.8326e-04, -2.1587e-05),
    12: (0.0, 1.3216e-03, -3.0891e-05),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.5947, 0.8, (1.883, 40.8)),  # 1
        (7.3341, 2.0, None),
        (8.1581, 1.3, (1.946, 18)),
        (11.0345, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.3567, 1.6, (1.592, 67.1)),
        (-18.0652, 0.1, None),
        (5.7006, 1.5, (1.883, 40.8)),
        (-10.1432, 0.6, (1.9037, 31.3)),
        (3.1049, d10, None),  # 10
        (-247.6705, 1.9, (1.5327, 56.2)),
        (-9.746, d12, None),
        (0.0, 0.3, (1.5444, 70.5)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5163, 64.1)),  # 15
        (0.0, 0.6, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
