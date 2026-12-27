"""US8503093B2/example-5: zoom lens, 6 elements, 4.12 to 19.4 mm, f/2.68 to 7.16. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.12, 2.68, 40.04, 10.838, 2.91),
    2: (8.94, 4.09, None, 4.059, 7.609),
    3: (19.4, 7.16, None, 0.934, 17.806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0284, -4.99236e-04, 1.29842e-05, -7.35509e-06, 3.7711e-07),
    4: (-5.4453, -4.69828e-04, 2.45045e-05, -1.00766e-05, 5.5925e-07),
    6: (-0.9017, -3.92054e-04, 4.86503e-06, -2.76862e-06, 0.0),
    12: (-7.5208, -1.32246e-03, 1.481e-05, 1.77832e-06, -6.60718e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-182.1496, 0.6, (1.6968, 55.52)),  # 1
        (4.3497, 1.15, None),
        (6.5115, 1.65, (1.6074, 27)),
        (14.2205, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (5.4468, 1.4, (1.59201, 67.05)),
        (-11.533, 0.1, None),
        (3.7043, 1.45, (1.6968, 55.52)),
        (-17.8839, 0.4, (1.801, 34.96)),
        (2.4415, d10, None),  # 10
        (1000.0, 1.85, (1.5311, 55.91)),
        (-6.9478, 1.542, None),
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
