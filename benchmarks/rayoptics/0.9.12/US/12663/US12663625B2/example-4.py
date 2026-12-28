"""US12663625B2/example-4: zoom lens, 19 elements, 24.72 to 131 mm, f/4.08 to 4.12. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d28, d30, d33
    1: (24.72, 4.08, 38.54, 0.8, 23.11, 6.67, 2.21, 16.63, 13.4),
    2: (69.21, 4.08, 17.36, 29.34, 6.82, 2.47, 3.4, 15.44, 32.85),
    3: (131.0, 4.12, 9.38, 48.34, 2.39, 0.99, 1.33, 17.51, 47.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -2.19979e-06, -3.92638e-09, 2.16253e-11, 1.20024e-13, -1.24115e-15),
    20: (0.0, 1.02026e-05, 1.45605e-08, -4.60953e-11, 3.55563e-13, -1.81015e-15),
    27: (0.0, -3.27702e-05, -2.50635e-08, 7.81546e-10, -4.86515e-12, 1.11082e-14),
    28: (0.0, -3.94923e-06, -7.45729e-09, 8.07531e-10, -5.29537e-12, 1.24312e-14),
}  # fmt: skip


def rows(d5, d13, d22, d28, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (118.633, 2.1, (1.85478, 24.8)),  # 1
        (74.843, 6.06, (1.59522, 67.7)),
        (341.871, 0.15, None),
        (71.109, 5.75, (1.59522, 67.7)),
        (363.658, d5, None),  # 5
        (167.733, 1.3, (1.883, 40.8)),
        (20.705, 5.15, None),
        (1990.121, 1.1, (1.59522, 67.7)),
        (21.243, 4.62, (1.85478, 24.8)),
        (114.728, 1.63, None),  # 10
        (-67.322, 3.73, (1.65412, 39.7)),
        (-21.185, 1.05, (1.76385, 48.5)),
        (-411.223, d13, None),
        (0.0, 0.4, None),  # 14: stop
        (37.481, 2.89, (2.001, 29.1)),  # 15
        (250.547, 0.8, None),
        (32.984, 1.1, (1.883, 40.8)),
        (20.601, 5.92, (1.48749, 70.2)),
        (-79.896, 3.1, None),
        (-24.603, 1.05, (1.7888, 28.4)),  # 20
        (46.293, 2.86, (1.497, 81.5)),
        (-206.809, d22, None),
        (30.041, 6.55, (1.59522, 67.7)),
        (-50.542, 0.35, None),
        (34.114, 5.69, (1.59522, 67.7)),  # 25
        (-70.22, 0.15, None),
        (-3487.44, 1.7, (1.854, 40.4)),
        (104.295, d28, None),
        (108.171, 0.9, (1.804, 46.5)),
        (26.004, d30, None),  # 30
        (-116.406, 1.4, (1.6134, 44.3)),
        (37.527, 5.58, (1.84666, 23.8)),
        (1518.207, d33, None),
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
