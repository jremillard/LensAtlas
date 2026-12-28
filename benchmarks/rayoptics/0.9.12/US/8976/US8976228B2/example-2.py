"""US8976228B2/example-2: zoom lens, 11 elements, 15.43 to 59 mm, f/2.88 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d21, d23
    1: (15.43, 2.88, 33.82, 0.95, 20.14, 0.5, 10.5, 6.77),
    2: (29.2, 4.57, 21.61, 5.27, 9.22, 2.4, 21.44, 4.92),
    3: (59.0, 5.94, 11.26, 15.95, 1.2, 0.03, 36.52, 5.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-3555.2, 3.96781e-06, -7.61401e-09, 0.0, 0.0),
    8: (0.185296, 2.96876e-06, 9.37786e-08, -5.5019e-10, 3.591e-12),
    13: (-0.435412, -5.94557e-06, 1.25897e-07, -6.81003e-10, 6.15497e-11),
    14: (110.502, 4.7642e-06, -1.87289e-08, 4.49787e-09, 0.0),
    23: (1.42856, 1.36245e-06, -1.07968e-07, 9.40144e-10, -2.01915e-12),
}  # fmt: skip


def rows(d6, d12, d20, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (194.535, 1.7, (1.84666, 23.9)),  # 1
        (67.437, 0.47, None),
        (84.543, 2.3, (1.7725, 49.6)),
        (942.123, 0.15, None),
        (43.809, 2.8, (1.7725, 49.6)),  # 5
        (270.3, d6, None),
        (803.525, 1.3, (1.85135, 40.1)),
        (14.766, 5.84, None),
        (-51.416, 1.0, (1.6968, 55.5)),
        (61.434, 0.15, None),  # 10
        (23.892, 2.19, (1.94595, 18)),
        (59.994, d12, None),
        (14.288, 2.45, (1.84954, 40.1)),
        (167.988, 0.15, None),
        (11.505, 3.5, (1.7725, 49.6)),  # 15
        (-158.407, 0.5, (1.80518, 25.4)),
        (7.102, 1.66, None),
        (-787.928, 1.5, (1.48749, 70.2)),
        (-37.14, 1.0, None),
        (0.0, d20, None),  # 20: stop
        (0.0, d21, None),
        (149.305, 4.4, (1.58313, 59.4)),
        (-32.679, d23, None),
        (0.0, 1.6, (1.51633, 64.1)),
        (0.0, 1.6, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
