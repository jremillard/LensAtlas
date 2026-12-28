"""US9575296B2/example-3: zoom lens, 10 elements, 2.65 to 6.12 mm, f/1.24 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d18
    1: (2.65, 1.24, 48.53, 13.26, 4.67, 2.73),
    2: (4.04, 1.46, 36.6, 6.5, 2.86, 4.54),
    3: (6.12, 1.9, 26.11, 3.65, 0.15, 7.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.998229, -2.24918e-04, 1.13961e-06, 1.08949e-07, -8.62967e-09, 1.56632e-23),
    10: (-77.2107, 2.3668e-04, 1.04466e-05, 4.78774e-08, -6.14514e-09, 0.0),
}  # fmt: skip


def rows(d7, d8, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.593, 1.0, (2.001, 29.1)),  # 1
        (7.052, 7.65, None),
        (-19.072, 0.75, (1.6516, 58.5)),
        (26.591, 0.57, None),
        (30.135, 0.7, (1.60311, 60.6)),  # 5
        (14.131, 1.99, (1.94595, 18)),
        (60.753, d7, None),
        (0.0, d8, None),  # 8: stop
        (11.625, 2.8, (1.55332, 71.7)),
        (-36.871, 0.15, None),  # 10
        (14.886, 4.5, (1.43875, 94.9)),
        (-9.332, 0.15, None),
        (14.679, 0.6, (1.90366, 31.3)),
        (5.065, 1.68, (1.60311, 60.6)),
        (6.777, 1.35, None),  # 15
        (9.963, 2.73, (1.83481, 42.7)),
        (-6.576, 0.75, (1.7552, 27.5)),
        (19.244, d18, None),
        (0.0, 2.0, (1.52, 61.4)),
        (0.0, 0.45, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
