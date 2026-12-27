"""US8325425B2/table-21: zoom lens, 8 elements, 7 to 46.108 mm, f/3.43 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (7.0002, 3.42534, 31.0628, 0.6, 16.6466, 2.3747, 6.2903, 0.507677),
    2: (17.9935, 4.28755, None, 6.5818, 2.8215, 3.4807, 9.7403, 0.547387),
    3: (46.1078, 5.96646, None, 17.3687, 1.0, 17.1718, 1.5619, 0.501603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.56239e-05, -6.94009e-07, 1.8122e-08, -8.02787e-11),
    5: (-1.98341, 1.07747e-03, -7.31374e-06, 1.86112e-07, 5.59108e-10),
    9: (-0.353088, 4.87967e-05, 2.95696e-05, -7.13705e-06, 7.21043e-07),
    14: (0.0, 6.02721e-05, 2.35414e-06, -1.45477e-07, 3.81222e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.67895, 0.8, (2.0017, 20.6)),  # 1
        (16.21267, 3.2, (1.72916, 54.7)),
        (174.7444, d3, None),
        (-53.85976, 1.1, (1.85976, 40.6)),
        (5.71997, 0.9263, None),  # 5
        (7.76084, 1.7, (2.0017, 20.6)),
        (16.00169, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.2808, 2.5, (1.85135, 40.1)),
        (7.80657, 0.4, (2.0017, 20.6)),  # 10
        (3.57214, 0.5, None),
        (9.44005, 1.5, (1.7725, 49.6)),
        (214.2213, d13, None),
        (12.42141, 1.8, (1.62299, 58.1)),
        (-75.23346, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
