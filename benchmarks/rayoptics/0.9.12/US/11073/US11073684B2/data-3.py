"""US11073684B2/data-3: zoom lens, 11 elements, 18.57 to 53.41 mm, f/4.12 to 5.71. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d12, d14, d21
    1: (18.57, 4.12, 36.34, 0.92, 21.93, 4.07, 2.21, 1.29),
    2: (34.92, 4.93, 21.36, 16.52, 8.73, 4.14, 2.14, 11.18),
    3: (53.41, 5.71, 14.35, 26.85, 3.4, 4.63, 1.65, 19.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.61053e-04, 7.9223e-07, 1.89252e-08, -2.39009e-10, 3.7686e-12),
}  # fmt: skip


def rows(d3, d9, d12, d14, d21):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.149, 1.6, (1.80518, 25.4)),  # 1
        (35.132, 6.92, (1.60311, 60.6)),
        (266.045, d3, None),
        (38.823, 1.0, (1.91082, 35.3)),
        (11.173, 6.6, None),  # 5
        (-54.453, 0.85, (1.6968, 55.5)),
        (24.324, 0.21, None),
        (19.094, 3.98, (1.85478, 24.8)),
        (532.538, d9, None),
        (0.0, 2.75, None),  # 10: stop
        (387.889, 1.51, (1.48749, 70.2)),
        (-32.737, d12, None),
        (-23.815, 0.68, (1.7725, 49.6)),
        (-547.091, d14, None),
        (14.949, 4.35, (1.59522, 67.7)),  # 15
        (-65.249, 0.2, None),
        (18.168, 4.0, (1.72, 50.2)),
        (-29.9, 0.65, (1.91082, 35.3)),
        (17.833, 1.22, None),
        (54.0, 1.7, (1.5311, 55.9)),  # 20
        (-153.32, d21, None),
        (0.0, 35.5, None),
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
