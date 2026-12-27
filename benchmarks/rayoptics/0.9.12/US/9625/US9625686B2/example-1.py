"""US9625686B2/example-1: zoom lens, 15 elements, 10 to 100 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.0, 3.5, 41.245, 2.301, 19.357, 6.26, 13.251741),
    2: (50.02, 4.8, None, 37.043, 5.095, 3.363, 39.09934),
    3: (100.0, 5.6, None, 53.748, 2.4, 3.524, 42.514339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.54e-05, -2.59e-08, 3.23e-10, 6.63e-12),
    23: (-1.3689, -1.24e-05, 6.5e-07, -5.31e-09, 1.67e-10),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (459.647, 1.6, (1.95366, 30.27)),  # 1
        (57.423, 6.819, (1.49782, 82.51)),
        (-154.085, 0.1, None),
        (56.956, 5.161, (1.878896, 41.01)),
        (569.648, d5, None),  # 5
        (38.479, 1.2, (1.882991, 40.76)),
        (8.366, 3.937, None),
        (-16.649, 1.2, (1.864046, 41.96)),
        (53.63, 0.1, None),
        (21.938, 3.669, (1.846659, 23.78)),  # 10
        (-14.738, 0.417, None),
        (-12.219, 1.2, (1.882997, 40.76)),
        (-43.622, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (23.408, 3.198, (1.754999, 52.31)),  # 15
        (-31.88, 0.1, None),
        (15.118, 3.851, (1.49782, 82.51)),
        (-19.673, 1.2, (1.856445, 26.89)),
        (59.726, 2.566, None),
        (-68.834, 1.2, (1.822803, 45.06)),  # 20
        (7.553, 3.351, (1.878191, 37.36)),
        (24.293, d22, None),
        (16.648, 3.632, (1.49782, 82.51)),
        (-23.75, 0.1, None),
        (-553.763, 4.361, (1.57776, 40.84)),  # 25
        (-8.231, 1.2, (1.882997, 40.76)),
        (-42.498, d27, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
