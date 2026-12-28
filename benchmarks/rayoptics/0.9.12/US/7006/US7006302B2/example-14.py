"""US7006302B2/example-14: zoom lens, 7 elements, 7.959 to 23.85 mm, f/3.19 to 4.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (7.959, 3.19, 30.0, 19.64, 1.43, 5.56),
    2: (15.018, 3.55, 16.64, 7.54, 9.56, 4.0),
    3: (23.85, 4.35, 10.63, 2.2, 17.93, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.972, -7.21162e-05, -4.84391e-06, 1.75836e-07, 1.94666e-09),
    4: (1884.188, -2.7529e-04, -7.9031e-06, 3.09273e-07, -5.54978e-11),
    6: (0.014, 1.17229e-04, -9.88926e-06, 0.0, 0.0),
    7: (0.0, 3.03311e-04, -1.40106e-05, 8.25907e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.606, 1.2, (1.60762, 63.76)),  # 1
        (7.9, 3.34, None),
        (30.296, 2.4, (1.58423, 30.49)),
        (273.072, d4, None),
        (0.0, 0.8, None),  # 5: stop
        (9.472, 2.0, (1.75881, 50.65)),
        (300.944, 0.1, None),
        (14.801, 2.4, (1.788, 47.4)),
        (-22.681, 2.88, (1.7114, 28.95)),
        (4.827, 1.3, None),  # 10
        (10.058, 1.5, (1.729, 54.8)),
        (18.866, d12, None),
        (-114.527, 2.0, (1.74637, 52.26)),
        (-18.783, d14, None),
        (0.0, 0.96, (1.54771, 62.84)),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.48, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
