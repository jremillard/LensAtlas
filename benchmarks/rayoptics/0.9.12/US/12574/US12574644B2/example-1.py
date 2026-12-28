"""US12574644B2/example-1: zoom lens, 16 elements, 18.54 to 67.57 mm, f/4.12 to 4.14. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d22, d26, d30
    1: (18.54, 4.12, 47.605, 0.8, 19.5, 10.41, 4.08, 4.0, 14.51),
    2: (42.33, 4.16, 27.065, 21.9, 5.66, 3.29, 3.04, 10.36, 30.75),
    3: (67.57, 4.14, 17.735, 39.28, 2.0, 1.5, 2.14, 8.67, 49.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.3627e-05, -2.35503e-07, 1.17667e-09, -2.38006e-12, -7.77811e-15),
    7: (0.0, 1.64056e-05, -2.67123e-07, 1.0933e-09, -1.70482e-12, -1.17335e-14),
    13: (0.0, 8.37635e-07, 3.71574e-08, -1.20706e-11, 7.2347e-13, 0.0),
    14: (0.0, 9.6783e-06, 5.45736e-08, -1.82974e-11, 1.23742e-12, 0.0),
    21: (0.0, -2.30353e-05, 2.64053e-08, -9.83297e-11, -9.22748e-13, 6.87586e-15),
    22: (0.0, 3.3774e-05, -5.89139e-08, -1.26934e-10, 1.70839e-13, 3.78792e-16),
    25: (0.0, 7.19524e-07, -1.10451e-07, 1.41942e-10, 0.0, 0.0),
    26: (0.0, 1.80873e-06, -5.54625e-08, 1.60307e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.412, 1.0, (1.94595, 18)),  # 1
        (77.183, 5.78, (1.59282, 68.6)),
        (1308.973, d3, None),
        (235.268, 1.3, (1.7725, 49.6)),
        (15.031, 8.55, None),  # 5
        (-175.835, 1.0, (1.76802, 49.2)),
        (68.042, 0.2, None),
        (57.965, 4.57, (1.85478, 24.8)),
        (-77.178, 1.76, None),
        (-29.467, 1.0, (1.59282, 68.6)),  # 10
        (-83.476, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (26.711, 4.24, (1.6935, 53.2)),
        (103.769, d14, None),
        (20.706, 1.7, (1.95375, 32.3)),  # 15
        (13.518, 6.82, (1.497, 81.6)),
        (213.033, 1.63, None),
        (-75.563, 2.58, (1.60342, 38)),
        (-27.345, 1.2, (1.85451, 25.2)),
        (-68.997, 0.2, None),  # 20
        (42.731, 6.17, (1.497, 81.5)),
        (-20.379, d22, None),
        (-41.651, 3.19, (1.94595, 18)),
        (-29.447, 0.72, None),
        (-57.948, 1.29, (1.76802, 49.2)),  # 25
        (29.296, d26, None),
        (49.456, 4.01, (1.59349, 67)),
        (-236.915, 1.36, None),
        (-68.193, 1.0, (1.8042, 46.5)),
        (374.412, d30, None),  # 30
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
