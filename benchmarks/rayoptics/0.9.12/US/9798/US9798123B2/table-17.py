"""US9798123B2/table-17: zoom lens, 18 elements, 24.15 to 340 mm, f/3.5 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d26, d31
    1: (24.15, 3.5, 31.4, 3.514, 45.351, 4.278, 11.633, 41.897843),
    2: (99.59, 5.1, 8.0, 66.509, 18.529, 5.255, 2.831, 75.994899),
    3: (340.0, 6.2, 2.4, 104.383, 2.0, 5.378, 2.0, 97.64703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.514e-06, 1.04e-09, 5.666e-12, 3.331e-14),
    27: (0.0, -1.447e-05, 8.724e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (259.159, 2.2, (1.8515, 40.8)),  # 1
        (87.212, 8.37, (1.497, 81.6)),
        (-629.04, 0.1, None),
        (84.516, 6.87, (1.59522, 67.7)),
        (629.551, d5, None),  # 5
        (65.577, 0.2, (1.52972, 42.7)),
        (49.788, 1.6, (1.834, 37.2)),
        (22.339, 8.46, None),
        (-108.716, 1.5, (1.883, 40.8)),
        (59.068, 0.2, None),  # 10
        (35.494, 7.3, (1.76182, 26.5)),
        (-24.217, 1.3, (1.83481, 42.7)),
        (-84.368, 1.9, None),
        (-25.933, 1.3, (1.6968, 55.5)),
        (-199.735, d15, None),  # 15
        (0.0, 1.4, None),  # 16: stop
        (61.696, 3.44, (1.618, 63.4)),
        (-81.978, 0.1, None),
        (35.526, 3.65, (1.497, 81.6)),
        (-382.332, 0.15, None),  # 20
        (32.215, 4.18, (1.497, 81.6)),
        (-75.34, 1.2, (1.8, 29.9)),
        (41.357, d23, None),
        (-119.191, 1.3, (1.741, 52.7)),
        (31.975, 2.44, (1.84666, 23.8)),  # 25
        (67.247, d26, None),
        (82.546, 4.14, (1.61881, 63.8)),
        (-33.323, 0.1, None),
        (-237.949, 1.2, (1.6393, 44.9)),
        (34.797, 4.98, (1.48749, 70.2)),  # 30
        (107.049, d31, None),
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
