"""US8203793B2/example-7: zoom lens, 13 elements, 18.39 to 28.67 mm, f/1.86 to 2.62. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d18, d23, d29
    1: (18.39, 1.86, 33.57, 34.3, 34.18, 0.7, 9.19, 0.65, 0.25),
    2: (22.31, 2.18, 28.67, 25.09, 29.51, 7.66, 10.36, 6.39, 0.24),
    3: (28.67, 2.62, 23.05, 16.16, 20.8, 18.36, 8.27, 15.41, 0.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.95177e-05, -4.0828e-08, 7.94835e-11, -1.06575e-13, 0.0),
    8: (0.0, 1.14504e-05, -4.08356e-08, 5.43211e-11, -2.98724e-14, -9.67414e-17),
}  # fmt: skip


def rows(d8, d14, d16, d18, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.21, 2.2, (1.6968, 55.5)),  # 1
        (23.917, 5.42, None),
        (44.241, 1.75, (1.6968, 55.5)),
        (26.817, 7.28, None),
        (-482.036, 1.8, (1.65844, 50.9)),  # 5
        (57.214, 1.0, None),
        (71.177, 3.6, (1.52996, 55.8)),
        (66.693, d8, None),
        (295.094, 5.93, (1.54814, 45.8)),
        (-45.467, 0.53, None),  # 10
        (64.632, 3.88, (1.6727, 32.1)),
        (-304.211, 1.82, None),
        (-67.502, 2.2, (1.65844, 50.9)),
        (-2511.881, d14, None),
        (88.829, 2.58, (1.56384, 60.7)),  # 15: stop
        (-74.024, d16, None),
        (30.089, 1.0, (2.105, 17.2)),
        (22.405, d18, None),
        (-19.818, 1.35, (1.8, 29.9)),
        (92.804, 7.6, (1.497, 81.5)),  # 20
        (-23.851, 0.15, None),
        (117.444, 7.9, (1.48749, 70.2)),
        (-31.516, d23, None),
        (89.23, 3.49, (1.77071, 23)),
        (-290.33, 10.53, None),  # 25
        (0.0, 30.3, (1.51633, 64.1)),
        (0.0, 0.0, None),
        (0.0, 21.0, (1.6968, 55.5)),
        (0.0, d29, None),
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
