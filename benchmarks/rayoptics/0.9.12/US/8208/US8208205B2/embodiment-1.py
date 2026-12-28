"""US8208205B2/embodiment-1: zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.45, 3.29, 31.03, 12.73, 9.0, 1.018448),
    2: (12.42, 4.44, 17.35, 3.45, 13.51, 1.025523),
    3: (18.38, 5.6, 11.92, 0.2, 18.01, 1.037243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.402199, -1.41178e-04, -1.83832e-06, -1.15962e-07, -1.27363e-08),
    3: (-5.26684, 4.03541e-04, 1.47163e-06, -1.20687e-07, 1.06321e-10),
    5: (0.0129692, 3.15179e-04, 4.746e-05, -1.50081e-06, 2.97778e-07),
    6: (0.0, 2.35966e-03, -1.91681e-05, 0.0, 0.0),
    8: (-0.671535, 5.34148e-04, 1.62007e-04, -1.11914e-06, 1.92201e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-42.804, 1.0, (1.864, 40.6)),  # 1
        (7.144, 1.68, None),
        (13.361, 1.7, (1.9211, 22.4)),
        (55.36, d4, None),
        (4.9, 1.9, (1.76802, 49.2)),  # 5: stop
        (-98.8, 0.13, None),
        (38.88, 0.9, (1.84666, 23.8)),
        (5.665, 0.6, None),
        (-11.172, 0.7, (1.59201, 67)),
        (-5.927, d10, None),  # 10
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, d12, None),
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
