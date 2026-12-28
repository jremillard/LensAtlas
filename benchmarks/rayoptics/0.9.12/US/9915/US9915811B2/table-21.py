"""US9915811B2/table-21: zoom lens, 17 elements, 28.7 to 43.88 mm, f/4.6. RayOptics 0.9.12.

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
    1: (28.7, 4.6, 45.3, 24.743, 5.032, 23.954, 66.070151),
    2: (35.0, 4.6, 38.9, 14.965, 9.756, 15.895, 74.130475),
    3: (43.88, 4.6, 32.3, 7.088, 16.65, 5.93, 84.095257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.965e-06, -1.833e-10, 9.625e-13, -2.739e-15),
    29: (0.0, -3.186e-06, 1.201e-09, -2.848e-12, 3.902e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.64, 2.05, (1.7725, 49.6)),  # 1
        (27.201, 0.2, (1.52972, 42.7)),
        (23.035, 9.7, None),
        (66.845, 1.95, (1.72916, 54.7)),
        (32.191, 8.67, None),  # 5
        (-87.917, 2.33, (1.618, 63.4)),
        (46.539, 5.24, None),
        (53.814, 8.95, (1.6134, 44.3)),
        (-122.685, d9, None),
        (56.394, 3.48, (1.58144, 40.7)),  # 10
        (177.94, 2.36, None),
        (140.867, 1.5, (1.8, 29.9)),
        (28.694, 6.66, (1.59551, 39.2)),
        (-173.644, 6.545, None),
        (72.548, 3.82, (1.497, 81.6)),  # 15
        (-116.078, 1.57, None),
        (0.0, d17, None),  # 17: stop
        (-84.818, 1.5, (1.816, 46.6)),
        (35.711, 4.6, (1.65412, 39.7)),
        (-67.461, 0.96, None),  # 20
        (-159.881, 1.5, (1.834, 37.2)),
        (71.757, 0.94, None),
        (66.173, 2.36, (1.80518, 25.4)),
        (387.509, d24, None),
        (34.203, 5.6, (1.8061, 40.9)),  # 25
        (0.0, 1.53, (1.83481, 42.7)),
        (22.017, 11.65, (1.497, 81.6)),
        (-55.216, 1.21, None),
        (-3234.831, 0.3, (1.52972, 42.7)),
        (-3234.831, 2.55, (1.834, 37.2)),  # 30
        (34.948, 7.35, (1.48749, 70.2)),
        (-100.886, d32, None),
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
