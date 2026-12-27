"""US8503093B2/example-1: zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.75 to 7.16. RayOptics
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
    1: (4.11, 2.75, 40.07, 12.195, 3.709, 1.456),
    2: (8.92, 4.14, None, 4.524, 8.363, 1.636),
    3: (19.37, 7.16, None, 0.971, 18.975, 2.092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.4923, -3.0012e-04, -8.0514e-05, 5.1207e-06, -8.8966e-08),
    4: (0.0, -6.7682e-04, -3.727e-05, 2.114e-06, 3.0494e-08),
    6: (-0.9605, -1.0692e-04, 0.0, 0.0, 0.0),
    7: (-5.5, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 7.6262e-04, -3.1283e-05, 9.2829e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-53.7096, 0.65, (1.755, 52.34)),  # 1
        (4.5989, 1.1, None),
        (9.5753, 2.0, (1.6074, 27)),
        (227.121, d4, None),
        (0.0, -0.4, None),  # 5: stop
        (4.7065, 1.6, (1.49589, 82.24)),
        (-9.3977, 0.1, None),
        (4.4565, 1.45, (1.83481, 42.73)),
        (42.735, 0.4, (1.90366, 31.27)),
        (2.7198, d10, None),  # 10
        (200.0, 1.7, (1.53153, 55.95)),
        (-8.303, d12, None),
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
