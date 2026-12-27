"""US12724253B2/example-5: zoom lens, 10 elements, 3.69 to 14.02 mm, f/1.96 to 4.73. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (3.69, 1.96, 55.88, 18.55, 3.71, 0.95),
    2: (7.24, 3.95, None, 10.5, 1.05, 11.66),
    3: (14.02, 4.73, None, 2.44, 10.63, 10.13),
}

ASPHERES = {  # surface: K, A4
    8: (-1.97205, 1.86383e-04),
    9: (-0.869262, 3.02826e-04),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.799, 0.71, (1.83481, 42.7)),  # 1
        (9.795, 6.07, None),
        (-14.573, 0.6, (1.7725, 49.6)),
        (13.14, 0.72, None),
        (15.29, 1.94, (1.95906, 17.5)),  # 5
        (104.715, d6, None),
        (0.0, 0.14, None),  # 7: stop
        (9.539, 4.38, (1.58313, 59.4)),
        (-45.724, 1.07, None),
        (23.764, 1.48, (1.6968, 55.5)),  # 10
        (-30.067, 0.6, (1.7552, 27.5)),
        (8.475, 1.67, None),
        (13.371, 2.39, (1.552, 70.7)),
        (-11.277, d14, None),
        (-33.738, 0.83, (1.95906, 17.5)),  # 15
        (-14.786, 1.5, None),
        (-12.441, 0.6, (2.0509, 26.9)),
        (-115.47, d18, None),
        (15.567, 1.2, (1.552, 70.7)),
        (184.405, 2.6, None),  # 20
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
