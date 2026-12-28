"""US8736973B2/example-5: zoom lens, 7 elements, 5 to 18.4 mm, f/2.06 to 5.4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (5.0, 2.06, 34.24, 15.25, 3.04, 2.41),
    2: (11.63, 4.6, 18.43, 4.49, 11.52, 2.23),
    3: (18.4, 5.4, 11.89, 1.51, 20.01, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, 2.09226e-04, 1.70339e-06, -1.19755e-07, 1.3528e-09),
    2: (-2.62077, 1.29671e-03, 1.56574e-05, -9.03408e-07, 1.5365e-08),
    7: (0.0879607, 1.06168e-04, 2.4474e-05, 4.22372e-07, 4.53528e-08),
    8: (-6769.06, 5.74591e-04, -2.28618e-06, 3.8775e-06, -8.81234e-08),
    13: (-43.3148, 4.78756e-04, -5.5854e-05, 5.50432e-06, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4155.627, 0.5, (1.84954, 40.1)),  # 1
        (5.962, 2.22, None),
        (9.85, 1.7, (1.92286, 18.9)),
        (19.092, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.5, None),
        (7.193, 1.81, (1.6935, 53.2)),
        (122.645, 0.55, None),
        (6.306, 1.61, (1.6968, 55.5)),
        (-11.995, 0.5, (1.90366, 31.3)),  # 10
        (4.864, 0.61, None),
        (11.653, 1.01, (1.8061, 40.7)),
        (69.822, 0.8, None),
        (0.0, d14, None),
        (11.334, 2.82, (1.60311, 60.6)),  # 15
        (54.008, d16, None),
        (0.0, 0.3, None),
        (0.0, 0.7, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.43, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
