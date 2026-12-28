"""US8625204B2/example-2: zoom lens, 8 elements, 4.4 to 34 mm, f/3.23 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (4.4, 3.23, 37.14, 0.92, 14.46, 3.83, 3.11),
    2: (11.53, 4.26, 18.57, 8.28, 5.72, 5.92, 6.03),
    3: (34.0, 6.08, 6.5, 16.44, 0.95, 14.98, 8.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (361.947, -1.95585e-04, 6.69951e-06, -1.40824e-07, -5.75275e-10),
    5: (-0.589189, 3.27647e-04, -4.65785e-06, 2.94644e-06, -1.08576e-07),
    11: (-0.0759968, -7.5317e-04, 4.48745e-05, -1.43274e-05, 2.18422e-06),
    12: (-38.4147, 4.17036e-04, 1.13711e-04, -2.43349e-05, 3.66953e-06),
    16: (0.977128, 5.02537e-05, 1.3867e-05, 1.16733e-06, 9.66865e-08),
    17: (22.8117, 1.56496e-04, 4.88771e-05, -2.47583e-06, 3.13609e-07),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.64, 0.5, (2.14352, 17.8)),  # 1
        (20.076, 3.0, (1.72916, 54.7)),
        (526.919, d3, None),
        (117.52, 0.5, (1.85135, 40.1)),
        (5.536, 2.79, None),  # 5
        (-17.976, 0.3, (1.61766, 57.9)),
        (21.173, 0.15, None),
        (11.793, 1.1, (1.94595, 18)),
        (41.899, d9, None),
        (0.0, 0.0, None),  # 10: stop
        (4.431, 1.58, (1.60801, 63.6)),
        (-38.15, 0.25, None),
        (4.986, 0.55, (1.94595, 18)),
        (3.361, 0.73, None),
        (0.0, d15, None),  # 15
        (9.497, 1.28, (1.55332, 71.7)),
        (28.353, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 2.42, None),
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
