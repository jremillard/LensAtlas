"""US8503093B2/example-6: zoom lens, 7 elements, 4.2 to 17.8 mm, f/2.93 to 7.39. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.2, 2.93, 39.5, 10.853, 3.649, 1.216),
    2: (8.65, 4.29, None, 3.959, 8.732, 0.974),
    3: (17.8, 7.39, None, 0.604, 18.498, 0.509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.9663, 7.57948e-04, -5.54924e-06, -5.41331e-06, 3.88224e-07),
    4: (4.0, 4.03158e-05, -7.41052e-05, -7.73247e-07, 1.43586e-07),
    6: (-0.1216, -1.77737e-03, -1.44113e-04, -5.7458e-06, 0.0),
    13: (4.5518, 8.74312e-04, -5.8109e-05, 4.65809e-06, -9.31475e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-53.6797, 0.6, (1.72916, 54.61)),  # 1
        (4.407, 1.3, None),
        (10.1496, 1.6, (1.6074, 27)),
        (401.3754, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (3.3492, 1.4, (1.6935, 53.18)),
        (-25.3374, 0.35, None),
        (15.8658, 0.4, (1.72825, 28.38)),
        (2.6358, 0.5, None),
        (6.2878, 1.0, (1.7725, 49.62)),  # 10
        (15.4609, d11, None),
        (19.2128, 1.8, (1.5311, 55.91)),
        (-11.7544, d13, None),
        (-16.9195, 0.6, (1.68893, 31.16)),
        (-29.7442, 0.303, None),  # 15
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.2, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, 0.6, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
