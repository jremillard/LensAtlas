"""US8503093B2/example-4: zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.84 to 7.32. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.11, 2.84, 40.01, 11.899, 3.546, 1.508),
    2: (8.92, 4.25, None, 4.311, 8.01, 1.689),
    3: (19.37, 7.32, None, 0.809, 18.161, 2.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.7505, -5.23556e-04, -6.38822e-05, 4.09147e-06, 8.3449e-08),
    4: (0.0, -8.82339e-04, -2.9772e-05, 2.56702e-06, 1.00043e-07),
    6: (-0.7502, -1.27311e-04, 0.0, 0.0, 0.0),
    7: (-10.5626, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 8.20445e-04, -3.35483e-05, 1.10407e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-88.0628, 0.6, (1.755, 52.34)),  # 1
        (4.5071, 1.1, None),
        (8.3914, 1.9, (1.6074, 27)),
        (48.1025, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.994, 1.45, (1.59252, 67.87)),
        (-12.2866, 0.1, None),
        (4.1282, 1.3, (1.804, 46.6)),
        (47.5532, 0.4, (1.90366, 31.27)),
        (2.5782, d10, None),  # 10
        (-109.7494, 1.7, (1.53153, 55.95)),
        (-7.7569, d12, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 15
        (0.0, 0.6, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
