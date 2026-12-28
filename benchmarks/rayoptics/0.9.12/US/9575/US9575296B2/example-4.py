"""US9575296B2/example-4: zoom lens, 9 elements, 2.59 to 5.94 mm, f/1.25 to 1.82. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.59, 1.25, 49.61, 16.27, 4.94, 3.88),
    2: (3.93, 1.46, 37.73, 8.26, 3.18, 5.64),
    3: (5.94, 1.82, 27.09, 4.51, 0.55, 8.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.82666, -2.67156e-04, -2.86003e-06, 1.26883e-07, -5.69068e-09),
    10: (-67.0555, 1.33759e-04, 5.71826e-06, 2.57656e-08, -3.10014e-09),
    15: (0.0, -7.4933e-05, 2.8689e-08, -2.73099e-07, 1.14677e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.341, 1.05, (2.001, 29.1)),  # 1
        (7.35, 7.01, None),
        (-24.345, 0.7, (1.7725, 49.6)),
        (23.447, 0.71, None),
        (24.178, 0.65, (1.7725, 49.6)),  # 5
        (13.991, 2.24, (1.94595, 18)),
        (123.813, d7, None),
        (0.0, d8, None),  # 8: stop
        (10.671, 2.86, (1.55332, 71.7)),
        (-34.862, 0.15, None),  # 10
        (15.038, 4.26, (1.43875, 94.9)),
        (-10.644, 0.15, None),
        (21.294, 0.55, (1.80518, 25.4)),
        (6.546, 1.18, None),
        (12.081, 3.48, (1.76802, 49.2)),  # 15
        (-6.369, 0.6, (1.64769, 33.8)),
        (27.848, d17, None),
        (0.0, 2.0, (1.52, 61.4)),
        (0.0, 0.5, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
