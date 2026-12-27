"""US10606047B2/example-12: zoom lens, 18 elements, 16.4 to 34 mm, f/2.9 to 2.92. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d31
    1: (16.4, 2.9, 53.9, 25.6, 3.0, 12.0, 28.551),
    2: (23.5, 2.9, None, 11.376, 8.539, 6.266, 37.243),
    3: (34.0, 2.92, None, 2.0, 11.662, 1.2, 52.408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.32066e-06, -2.90839e-09, -6.61517e-12, 8.98619e-15),
    2: (-1.0, 1.50281e-05, -5.84806e-09, 1.11035e-10, -4.24353e-13),
    3: (0.0, -1.65518e-06, 3.70661e-09, 1.62176e-11, -1.68192e-13),
    23: (0.0, -1.77911e-06, 2.96559e-09, -9.96675e-12, 3.84312e-14),
    31: (0.0, 1.45699e-05, 4.8854e-09, 2.17942e-11, -6.47982e-15),
}  # fmt: skip


def rows(d8, d16, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.0242, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 13.599, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (73.09691, 3.347, None),
        (-108.14702, 1.7, (1.497, 81.7)),  # 5
        (51.28745, 1.2, None),
        (49.11741, 5.183, (1.7552, 27.6)),
        (-189.76183, d8, None),
        (56.47818, 3.732, (1.64769, 33.7)),
        (-178.32704, 0.1, None),  # 10
        (49.11563, 1.0, (1.84666, 23.8)),
        (21.22809, 4.835, (1.60342, 38)),
        (54.71456, 5.921, None),
        (36.94523, 6.983, (1.497, 81.7)),
        (-38.41319, 1.4, (1.84666, 23.8)),  # 15
        (-64.26981, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-68.05346, 3.817, (1.84666, 23.8)),
        (-23.99004, 1.3, (1.90366, 31.3)),
        (-88.38043, 1.5, None),  # 20
        (-87.17709, 1.3, (1.804, 46.6)),
        (29.35808, 3.856, (1.80518, 25.4)),
        (129.21902, d23, None),
        (32.43952, 7.387, (1.497, 81.7)),
        (-47.46555, 0.1, None),  # 25
        (46.53091, 8.006, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (220.75671, 0.5, None),
        (83.84132, 5.139, (1.497, 81.7)),
        (-60.0, 2.0, (1.8061, 41)),  # 30
        (717.42318, d31, None),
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
