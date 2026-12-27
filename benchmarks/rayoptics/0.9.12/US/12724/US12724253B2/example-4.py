"""US12724253B2/example-4: zoom lens, 12 elements, 3.65 to 28.98 mm, f/1.44 to 3.3. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17, d21
    1: (3.65, 1.44, 55.62, 48.0, 1.09, 0.96),
    2: (14.34, 2.58, None, 9.9, 2.36, 13.87),
    3: (28.98, 3.3, None, 1.34, 10.54, 19.86),
}

ASPHERES = {  # surface: K, A4
    8: (-0.320404, -2.55905e-05),
    9: (2.83697, 4.40781e-05),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.188, 1.29, (1.497, 81.5)),  # 1
        (14.006, 8.0, None),
        (-35.563, 0.86, (1.7725, 49.6)),
        (16.513, 0.17, None),
        (17.223, 2.79, (1.95906, 17.5)),  # 5
        (39.26, d6, None),
        (0.0, 0.09, None),  # 7: stop
        (12.544, 3.78, (1.59201, 67)),
        (-98.106, 0.17, None),
        (14.787, 3.12, (1.713, 53.9)),  # 10
        (-345.49, 0.6, (1.72825, 28.5)),
        (9.231, 4.68, None),
        (-17.632, 0.72, (1.6968, 55.5)),
        (-16.355, 0.17, None),
        (15.66, 0.6, (1.89286, 20.4)),  # 15
        (13.461, 3.97, (1.59522, 67.7)),
        (-36.323, d17, None),
        (-39.722, 1.17, (1.95906, 17.5)),
        (-16.902, 1.13, None),
        (-12.305, 0.6, (1.7888, 28.4)),  # 20
        (-533.81, d21, None),
        (11.894, 0.92, (1.883, 40.8)),
        (17.308, 2.6, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
