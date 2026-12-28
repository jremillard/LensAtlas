"""US8514497B2/example-5: zoom lens, 6 elements, 4.6 to 17.76 mm, f/2.78 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (4.6, 2.78, 40.08, 11.97, 4.07, 2.91, 0.889877),
    2: (11.12, 4.33, 19.22, 2.9, 11.35, 2.75, 0.885175),
    3: (17.76, 5.93, 12.31, 0.5, 18.62, 2.6, 0.873097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.910365, 4.34254e-04, 8.20182e-08, 2.62593e-07, -5.29966e-09),
    5: (-0.805088, 8.32607e-04, 4.19416e-05, -4.53459e-06, 5.54859e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.908, 1.05, (1.98055, 32.3)),  # 1: stop
        (5.296, 1.49, None),
        (8.103, 1.47, (2.1625, 15.2)),
        (13.535, d4, None),
        (4.081, 1.99, (1.864, 40.6)),  # 5
        (-387.078, 0.5, (1.84666, 23.8)),
        (3.363, 0.63, None),
        (9.034, 0.94, (1.7725, 49.6)),
        (-22.918, d9, None),
        (22.853, 1.5, (1.64, 60.1)),  # 10
        (-31.667, d11, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, d13, None),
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
