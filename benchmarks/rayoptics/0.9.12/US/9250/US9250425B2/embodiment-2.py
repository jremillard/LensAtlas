"""US9250425B2/embodiment-2: zoom lens, 12 elements, 18.55 to 53.4 mm, f/3.26 to 5.82. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d18
    1: (18.55, 3.26, 38.98, 39.016, 8.652, 4.303, 2.055),
    2: (31.489, 4.48, 24.84, 20.557, 4.283, 2.0, 27.186),
    3: (53.4, 5.82, 14.95, 2.021, 5.181, 7.182, 39.642),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.9e-05, -8.58e-08, 9.26e-11),
    4: (0.0, 2.05e-05, -9.69e-08, -2.79e-11),
    9: (0.0, -1.65e-05, -2.22e-08, 9.92e-11),
    15: (0.0, 1.8e-05, -1.59e-09, 1.68e-10),
}  # fmt: skip


def rows(d6, d12, d15, d18):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.721, 1.532, (1.72, 43.69)),  # 1
        (17.365, 7.856, None),
        (180.645, 1.5, (1.6935, 53.19)),
        (28.414, 9.296, None),
        (38.882, 3.755, (1.84666, 23.78)),  # 5
        (81.886, d6, None),
        (22.886, 3.49, (1.72, 43.69)),
        (-117.145, 1.335, None),
        (45.289, 3.231, (1.51633, 64.07)),
        (-27.129, 1.0, (1.72047, 34.71)),  # 10
        (27.129449, 2.0, None),
        (0.0, d12, None),  # 12: stop
        (37.748, 0.8, (1.69895, 30.13)),
        (14.758, 4.948, (1.51633, 64.07)),
        (-25.712, d15, None),  # 15
        (-212.454, 1.984, (1.84666, 23.78)),
        (-20.235, 0.794, (1.834, 37.16)),
        (45.49, d18, None),
        (46.084, 4.105, (1.48749, 70.24)),
        (-46.084, 1.3, (1.72047, 34.71)),  # 20
        (3171.0942, 18.011, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 3.2, None),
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
