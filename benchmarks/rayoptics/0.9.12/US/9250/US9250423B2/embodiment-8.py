"""US9250423B2/embodiment-8: zoom lens, 12 elements, 45.399 to 143.998 mm, f/4.16 to 5.57.
RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18
    1: (45.3992, 4.16067, 13.3764, 3.307, 17.4202, 2.1961, 7.8723),
    2: (80.8535, 5.27904, 7.498, 16.5223, 6.6384, 4.1723, 16.6776),
    3: (143.9979, 5.56778, 4.2336, 41.4567, 0.6691, 1.6376, 25.1815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.24624e-05, 5.52659e-08, -1.3908e-09, 9.50405e-12),
    16: (0.0, 2.68519e-05, -7.20468e-07, 2.71295e-08, -3.6167e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.2151, 1.1, (1.8061, 33.3)),  # 1
        (33.0874, 4.2188, (1.5168, 64.2)),
        (-274.1124, d3, None),
        (-157.0925, 0.7, (1.8061, 33.3)),
        (16.1698, 2.3474, (1.94595, 18)),  # 5
        (54.9349, 1.2346, None),
        (-48.4477, 0.7, (1.72825, 28.3)),
        (84.7688, d8, None),
        (21.2411, 3.1934, (1.80998, 40.9)),
        (-79.7586, 0.2, None),  # 10
        (14.2108, 3.5322, (1.72916, 54.7)),
        (-144.6371, 1.4461, (2.001, 29.1)),
        (11.1176, 3.7127, None),
        (0.0, 5.1284, None),  # 14: stop
        (17.6632, 2.659, (1.5176, 63.5)),  # 15
        (-71.0344, d16, None),
        (111.5662, 0.6, (1.834, 37.3)),
        (16.9211, d18, None),
        (-40.638, 0.7, (1.48749, 70.4)),
        (-386.7876, 4.6949, None),  # 20
        (-127.1777, 2.5019, (1.84666, 23.8)),
        (-29.5691, 22.1976, None),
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
