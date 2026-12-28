"""US7085071B2/data-1: zoom lens, 8 elements, 5.005 to 14.599 mm, f/2.74 to 3.99. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d15, d17
    1: (5.00506, 2.7396, 32.7, 0.99851, 7.17869, 5.81377, 0.09877, 1.00032, 3.73689),
    2: (8.69831, 3.24, 18.8, 4.26725, 3.90788, 3.473, 2.44081, 1.43048, 3.30817),
    3: (14.59911, 3.992, 11.4, 6.6801, 1.49717, 1.09935, 4.8131, 3.23772, 1.49955),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 5.4542e-04, -3.8239e-06, 2.4998e-08),
    3: (0.0, -2.8489e-04, -5.8883e-07, -1.0797e-08),
    5: (0.0, 1.4736e-04, 1.108e-05, -2.372e-07),
    10: (0.0, -4.4622e-04, -8.1489e-06, -7.0861e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.6053, 12.5, (1.58423, 30.49)),  # 1
        (0.0, 0.15, None),
        (9.0934, 2.8, (1.6935, 53.21)),
        (-67.6293, d4, None),
        (-27.5574, 0.9, (1.7432, 49.34)),  # 5
        (4.7156, 0.9525, None),
        (5.8126, 1.9, (1.84666, 23.78)),
        (10.2732, d8, None),
        (0.0, d9, None),  # 9: stop
        (4.9855, 3.3547, (1.7432, 49.34)),  # 10
        (-40.0, 0.7, (1.84666, 23.78)),
        (4.4836, 1.3, None),
        (51.7818, 1.8, (1.6935, 53.21)),
        (-10.8001, d14, None),
        (0.0, d15, None),  # 15
        (7.1465, 2.3, (1.6393, 44.87)),
        (22.4866, d17, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 20
        (0.0, 1.0, None),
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
