"""US8542446B2/embodiment-1: zoom lens, 14 elements, 4.448 to 65.445 mm, f/3.44 to 6.16. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4482, 3.44055, 22.5359, 0.3, 16.7953, 3.4276, 2.0635, 0.482388),
    2: (17.0693, 4.49104, None, 10.7372, 5.1183, 9.1186, 2.6166, 0.508588),
    3: (65.4446, 6.16167, None, 21.3604, 0.3, 10.4391, 6.6167, 0.453829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.63481e-04, 3.11555e-05, -8.1775e-07, 8.06105e-09, 0.0),
    8: (0.0, -8.76674e-04, -1.1242e-05, 2.70324e-06, -1.33807e-07, 0.0),
    13: (0.0, -7.29201e-04, -1.17969e-05, -6.10823e-06, 6.74583e-07, -4.4824e-08),
    14: (0.0, 8.59168e-05, -2.47587e-05, -1.87567e-06, 1.46231e-07, -2.05601e-08),
    24: (0.0, -6.47588e-04, 8.67198e-05, -5.62682e-06, 1.9311e-07, -4.72323e-09),
    25: (0.0, -7.33472e-04, 3.89493e-05, -1.04425e-06, -4.32516e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.1223, 0.75, (1.84666, 23.8)),  # 1
        (24.3413, 0.01, (1.56732, 42.8)),
        (24.3413, 2.5725, (1.497, 81.6)),
        (669.018, 0.15, None),
        (24.1295, 1.7968, (1.72916, 54.7)),  # 5
        (79.1625, d6, None),
        (40.4152, 0.5, (1.87702, 37)),
        (4.9264, 3.7058, None),
        (-8.3381, 0.3, (1.72916, 54.7)),
        (-88.0181, 0.2287, None),  # 10
        (27.6301, 1.2146, (1.94595, 18)),
        (-34.0763, d12, None),
        (5.6165, 2.1545, (1.58332, 59.1)),
        (-22.7857, 0.5034, None),
        (8.0734, 1.2625, (1.497, 81.6)),  # 15
        (-490.3546, 0.01, (1.56732, 42.8)),
        (-490.3546, 0.3, (1.90366, 31.3)),
        (4.8127, 0.3581, None),
        (12.1596, 1.2029, (1.52996, 55.8)),
        (-11.6483, 0.4, None),  # 20
        (0.0, d21, None),  # 21: stop
        (30.1612, 0.5, (1.883, 40.8)),
        (8.209, d23, None),
        (9.6856, 2.2303, (1.52996, 55.8)),
        (-93.787, 2.3643, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
