"""US8441738B2/example-5: zoom lens, 18 elements, 29.77 to 307.06 mm, f/3.31 to 5.85. RayOptics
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
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d15, d21, d24, d26, d31
    1: (29.77, 3.31, 36.0, 2.75, 34.3, 7.47, 4.5, 12.83, 61.72),
    2: (93.64, 4.71, 13.01, 46.02, 17.7, 14.85, 4.59, 5.34, 89.4),
    3: (307.06, 5.85, 4.03, 81.01, 5.62, 18.83, 5.26, 0.69, 106.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.87017e-06, 4.30515e-09, -2.20373e-11, 5.73701e-14, -4.03876e-17),
    20: (0.0, 1.13609e-06, -6.20657e-10, 9.23654e-12, -1.72976e-14, 0.0),
    28: (-0.636581, 1.61737e-06, 7.30426e-10, -4.62842e-12, 3.46015e-16, -1.12167e-18),
}  # fmt: skip


def rows(d5, d15, d21, d24, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.487, 3.19, (1.84666, 23.8)),  # 1
        (91.088, 13.76, (1.497, 81.5)),
        (-917.791, 0.28, None),
        (83.177, 7.18, (1.56907, 71.3)),
        (191.287, d5, None),  # 5
        (73.03, 0.07, (1.51742, 52.4)),
        (77.767, 1.88, (1.72916, 54.7)),
        (19.799, 9.8, None),
        (-63.927, 1.61, (1.7725, 49.6)),
        (91.842, 0.32, (1.61937, 19.2)),  # 10
        (49.795, 0.21, None),
        (29.437, 7.18, (1.84666, 23.8)),
        (-53.513, 0.63, None),
        (-39.182, 1.42, (1.83481, 42.7)),
        (53.633, d15, None),  # 15
        (0.0, 0.87, None),  # 16: stop
        (42.969, 1.29, (1.80518, 25.4)),
        (24.17, 6.76, (1.497, 81.5)),
        (-70.641, 0.1, None),
        (41.273, 4.93, (1.48749, 70.2)),  # 20
        (-130.825, d21, None),
        (-104.845, 2.93, (1.84666, 23.8)),
        (-26.456, 0.96, (1.757, 47.8)),
        (70.908, d24, None),
        (-23.037, 1.45, (1.7725, 49.6)),  # 25
        (-33.297, d26, None),
        (64.945, 8.14, (1.58313, 59.4)),
        (-30.906, 0.24, None),
        (139.584, 9.07, (1.48749, 70.2)),
        (-24.498, 1.52, (1.801, 35)),  # 30
        (-569.768, d31, None),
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
