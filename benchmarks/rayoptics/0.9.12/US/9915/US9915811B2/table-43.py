"""US9915811B2/table-43: zoom lens, 17 elements, 28.7 to 44.06 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 23.647, 5.361, 24.461, 66.068483),
    2: (35.0, 4.6, 38.9, 14.287, 10.056, 15.465, 74.196898),
    3: (44.06, 4.6, 32.3, 6.365, 15.408, 5.816, 85.939606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.739e-06, -5.024e-10, 8.817e-14, -2.066e-15),
    29: (0.0, -2.973e-06, 6.725e-10, -1.17e-12, 3.312e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.358, 2.53, (1.816, 46.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.966, 7.56, None),
        (50.109, 1.65, (1.7725, 49.6)),
        (28.613, 10.5, None),  # 5
        (-79.656, 2.5, (1.64, 60.1)),
        (49.679, 5.57, None),
        (55.019, 8.85, (1.59551, 39.2)),
        (-121.594, d9, None),
        (63.182, 4.0, (1.62588, 35.7)),  # 10
        (157.222, 2.67, None),
        (97.531, 1.73, (1.80518, 25.4)),
        (28.966, 6.85, (1.60342, 38)),
        (-134.949, 5.847, None),
        (82.219, 3.43, (1.497, 81.6)),  # 15
        (-165.107, 1.73, None),
        (0.0, d17, None),  # 17: stop
        (-87.197, 1.5, (1.83481, 42.7)),
        (38.016, 4.54, (1.6398, 34.5)),
        (-65.237, 0.8, None),  # 20
        (-174.206, 1.5, (1.801, 35)),
        (74.279, 0.89, None),
        (65.982, 2.19, (1.80518, 25.4)),
        (229.516, d24, None),
        (33.851, 5.65, (1.8061, 33.3)),  # 25
        (0.0, 1.5, (1.834, 37.2)),
        (22.014, 11.52, (1.497, 81.6)),
        (-58.817, 0.75, None),
        (-4773.318, 0.2, (1.52972, 42.7)),
        (-4773.318, 1.5, (1.834, 37.2)),  # 30
        (34.332, 7.59, (1.48749, 70.2)),
        (-87.843, d32, None),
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
