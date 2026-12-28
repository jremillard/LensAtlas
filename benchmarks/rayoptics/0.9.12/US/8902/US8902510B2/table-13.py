"""US8902510B2/table-13: zoom lens, 9 elements, 5.14 to 14.81 mm, f/2.8 to 4.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.2, 22.064, 9.004, 0.531032),
    2: (10.01, 3.7, 25.4, 6.37, 14.52, 0.531889),
    3: (14.81, 4.5, 17.5, 1.0, 19.959, 0.532919),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.761e-05, -1.597e-07, -5.268e-09),
    11: (0.0, -8.177e-05, -1.17e-06, 0.0),
    12: (0.0, 3.629e-04, -7.95e-06, 2.269e-07),
    16: (0.0, 6.701e-04, -2.037e-05, 0.0),
    17: (0.0, 7.333e-04, 2.848e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.88, 1.637, (1.6968, 55.5)),  # 1
        (13.612, 0.167, (1.52972, 42.7)),
        (11.743, 1.0, None),
        (15.951, 1.2, (1.7725, 49.6)),
        (8.904, 3.415, None),  # 5
        (173.586, 1.2, (1.77251, 49.6)),
        (15.444, 4.416, None),
        (20.405, 2.245, (1.84666, 23.8)),
        (56.532, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.694, 5.814, (1.49833, 76.1)),
        (-33.767, 0.303, None),
        (11.864, 2.725, (1.497, 81.6)),
        (-13.66, 1.0, (1.834, 37.3)),
        (9.319, 0.438, None),  # 15
        (17.172, 2.288, (1.55332, 71.7)),
        (-24.667, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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
