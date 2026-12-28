"""US12174356B2/table-1: zoom lens, 7 elements, 15.46 to 43.65 mm, f/4.16 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d15
    1: (15.46, 4.16, 38.73, 36.48, 1.54, 8.25, 26.19),
    2: (24.0, 4.92, 29.65, 17.48, 1.6, 8.19, 34.03),
    3: (43.65, 6.5, 17.38, 0.92, 2.61, 7.18, 49.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.16999e-05, 9.64091e-08, -6.24666e-10, 1.15838e-11, 5.52161e-14),
    4: (0.0, -7.5802e-05, -6.07857e-10, 1.24373e-09, -5.09126e-12, -7.700126e-15),
    14: (0.0, -8.02055e-05, -6.36693e-07, -8.04272e-10, -6.04362e-11, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.305, 1.15, (1.63854, 55.4)),  # 1
        (14.228, 8.51, None),
        (-1000.0, 2.0, (1.5311, 55.9)),
        (54.155, 0.7, None),
        (201.759, 2.26, (1.84666, 23.8)),  # 5
        (-109.647, d6, None),
        (154.918, 1.8, (1.51742, 52.4)),
        (-41.663, 1.69, None),
        (0.0, 1.0, None),  # 9: stop
        (13.449, 3.04, (1.59522, 67.7)),  # 10
        (519.4, d11, None),
        (-462.121, 0.6, (1.84666, 23.8)),
        (29.053, d13, None),
        (-144.347, 1.64, (1.58313, 59.4)),
        (-64.118, d15, None),  # 15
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
