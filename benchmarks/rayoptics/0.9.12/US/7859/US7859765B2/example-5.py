"""US7859765B2/example-5: zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.09 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d16
    1: (6.46, 3.09, 33.315, 0.6, 11.48, 7.6, 1.43),
    2: (10.9, 4.23, None, 3.14, 5.26, 6.32, 6.38),
    3: (18.61, 6.0, None, 0.6, 1.5, 5.59, 13.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.12, 6.91729e-05, 3.81177e-07, 8.49052e-08, -1.93952e-09),
    3: (0.0, -1.64212e-03, -3.39862e-05, -1.11973e-06, 0.0),
    4: (0.0, -1.12011e-03, -2.95328e-05, -4.30068e-08, -3.29865e-09),
    7: (0.0, -5.1304e-05, -1.65894e-06, 1.31797e-08, 8.5736e-09),
    9: (0.0, -1.71801e-04, -7.56342e-07, 5.13068e-07, 0.0),
    12: (0.0, 1.37457e-03, 1.95338e-05, 5.13111e-06, 0.0),
    15: (-8.443, -2.51401e-03, 1.13928e-04, -4.62845e-06, 5.61581e-09),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.583, 7.4, (1.90366, 31.32)),  # 1
        (0.0, 0.4, None),
        (-436.681, 1.5, (1.7552, 27.51)),
        (-14.913, d4, None),
        (-10.244, 0.8, (1.883, 40.76)),  # 5
        (20.03, 1.54, (1.82114, 24.06)),
        (-25.471, d7, None),
        (0.0, -0.5, None),  # 8: stop
        (5.44, 2.3, (1.58313, 59.38)),
        (36.6, 0.58, (1.84666, 23.78)),  # 10
        (8.535, 2.5, (1.59201, 67.02)),
        (-34.209, d12, None),
        (-61.84, 1.6, (1.497, 81.54)),
        (-16.411, 0.7, None),
        (-7.459, 0.6, (1.53996, 59.46)),  # 15
        (-58.332, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.34, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
