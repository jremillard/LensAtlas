"""US12517333B2/example-1: zoom lens, 8 elements, 24.71 to 48.53 mm, f/4.63 to 6.48. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (24.71, 4.63, 36.23, 27.85, 10.04, 11.24, 16.94),
    2: (35.01, 5.66, 29.55, 11.87, 10.38, 10.91, 25.84),
    3: (48.53, 6.48, 23.08, 1.02, 10.3, 10.98, 37.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.06228e-06, -3.09541e-09, 7.24904e-11, -3.07809e-13, 9.19241e-16),
    17: (0.0, -1.01775e-04, 1.71677e-07, 1.83977e-10, -1.16025e-11, 2.80092e-14),
    18: (0.0, -9.00719e-05, 2.07355e-07, -1.21619e-10, -4.95038e-12, 1.35424e-14),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (238.756, 1.4, (1.63854, 55.4)),  # 1
        (18.479, 7.21, None),
        (994.673, 3.7, (1.5311, 55.9)),
        (56.399, 0.3, None),
        (28.004, 3.6, (1.69895, 30.1)),  # 5
        (65.231, d6, None),
        (21.644, 3.0, (1.90366, 31.3)),
        (-709.102, 2.6, None),
        (-102.707, 0.7, (1.84666, 23.9)),
        (16.164, 0.37, None),  # 10
        (26.583, 2.05, (1.7725, 49.6)),
        (-76.939, 2.0, None),
        (0.0, 6.15, None),  # 13: stop
        (0.0, d14, None),
        (-65.961, 2.95, (1.48749, 70.2)),  # 15
        (-21.205, d16, None),
        (-90.404, 3.5, (1.5311, 55.9)),
        (-1111.779, d18, None),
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
