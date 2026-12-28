"""US12574644B2/example-9: zoom lens, 12 elements, 20.61 to 67.92 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d19, d23
    1: (20.61, 4.12, 43.93, 0.8, 21.74, 5.84, 6.18, 23.22),
    2: (36.06, 4.12, 30.95, 15.33, 9.47, 4.22, 4.92, 36.01),
    3: (67.92, 4.12, 17.65, 31.36, 2.0, 1.71, 2.5, 60.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.75046e-06, -1.54524e-08, 3.07598e-11, 0.0),
    7: (0.0, -4.09005e-06, -2.24898e-08, -4.87715e-11, 0.0),
    13: (0.0, -7.4192e-07, 3.73579e-09, 4.74642e-11, 0.0),
    14: (0.0, 1.67881e-05, -5.31183e-08, 3.80372e-10, -1.7411e-12),
    18: (0.0, -5.70619e-06, -4.64821e-08, 0.0, 0.0),
    19: (0.0, 4.47491e-05, -7.21873e-08, 1.89339e-10, 0.0),
    22: (0.0, -3.84662e-06, -9.73329e-08, 9.91278e-11, 0.0),
    23: (0.0, -4.68484e-06, -9.19649e-09, -7.46306e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d17, d19, d23):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.623, 1.7, (1.86966, 20)),  # 1
        (54.681, 7.0, (1.72916, 54.7)),
        (332.373, d3, None),
        (112.822, 1.3, (1.76385, 48.5)),
        (14.111, 8.51, None),  # 5
        (-57.867, 1.0, (1.76802, 49.2)),
        (46.635, 0.2, None),
        (31.025, 6.12, (1.77047, 29.7)),
        (-48.121, 1.32, None),
        (-24.359, 1.0, (1.497, 81.6)),  # 10
        (-48.664, d11, None),
        (0.0, 1.55, None),  # 12: stop
        (26.696, 7.98, (1.58313, 59.5)),
        (-28.778, 0.2, None),
        (-73.914, 5.89, (1.497, 81.6)),  # 15
        (-13.975, 1.0, (1.7495, 35.3)),
        (471.087, d17, None),
        (46.673, 5.77, (1.4971, 81.6)),
        (-17.742, d19, None),
        (-49.406, 2.02, (1.84666, 23.8)),  # 20
        (-29.74, 0.96, None),
        (-48.807, 2.34, (1.76802, 49.2)),
        (33.29, d23, None),
        (0.0, 0.0, None),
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
