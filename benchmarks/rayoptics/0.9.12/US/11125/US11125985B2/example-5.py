"""US11125985B2/example-5: zoom lens, 26 elements, 29.038 to 100.18 mm, f/2.76 to 2.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d27, d30, d36
    1: (29.038, 2.76, 39.9, 1.352, 30.331, 7.453, 20.921),
    2: (100.18, 2.77, None, 55.377, 1.958, 1.201, 1.52),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 4.2850223e-07, -3.1135083e-08, 5.4891353e-09, -5.2328503e-10, 3.4983921e-11, -1.7979915e-12, 6.9269257e-14, -1.8152401e-15, 2.660516e-17, -4.7750137e-20, -5.2589462e-21, 8.1692857e-23, -4.0575361e-25, -2.2317454e-30, -2.8054348e-32, 5.8459684e-34, 6.257869e-36),
    19: (0.0, 1.9905763e-06, 1.5535514e-08, -3.2525521e-09, -1.932404e-10, 9.2702095e-12, 1.8556089e-11, -1.7129447e-12, -1.4345781e-13, 2.751491e-14, -1.3271973e-15, 1.1281959e-17, 7.9822695e-19, -1.6732247e-20, 0.0, 0.0, 0.0, 0.0),
    32: (0.0, -9.6245891e-07, 0.0, -1.438054e-09, 0.0, 2.5394744e-11, 0.0, -2.4737707e-13, 0.0, 1.4389602e-15, 0.0, -5.167694e-18, 0.0, 1.1221112e-20, 0.0, -1.3506704e-23, 0.0, 6.9189754e-27),
}  # fmt: skip


def rows(d18, d27, d30, d36):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.61165, 2.5, (1.8485, 43.79)),  # 1
        (48.99543, 29.39, None),
        (-68.26202, 2.5, (1.6956, 59.05)),
        (-104.05394, 0.121, None),
        (90.38693, 3.358, (1.85896, 22.73)),  # 5
        (116.98126, 3.999, None),
        (177.12494, 13.588, (1.497, 81.54)),
        (-194.81898, 0.12, None),
        (141.59167, 2.2, (1.89286, 20.36)),
        (105.2639, 16.399, None),  # 10
        (95.23834, 9.658, (1.43875, 94.66)),
        (-368.34863, 0.12, None),
        (111.14631, 2.2, (1.84666, 23.78)),
        (55.64903, 1.499, None),
        (58.23785, 12.444, (1.43875, 94.66)),  # 15
        (-901.67433, 0.12, None),
        (89.40339, 5.788, (1.92119, 23.96)),
        (335.92588, d18, None),
        (2745.44569, 2.0, (1.90366, 31.31)),
        (35.33679, 5.629, None),  # 20
        (-149.83833, 1.01, (1.5941, 60.47)),
        (32.26181, 2.726, (1.95375, 32.32)),
        (48.79556, 1.421, None),
        (54.70973, 5.204, (1.85025, 30.05)),
        (-97.73995, 3.628, None),  # 25
        (-32.27393, 1.0, (1.6956, 59.05)),
        (-85.925, d27, None),
        (-82.95613, 1.001, (1.95375, 32.32)),
        (93.48855, 3.016, (1.89286, 20.36)),
        (-371.78593, d30, None),  # 30
        (0.0, 1.0, None),  # 31: stop
        (256.58787, 4.081, (1.95375, 32.32)),
        (-76.93654, 0.12, None),
        (48.9216, 10.686, (1.55032, 75.5)),
        (-153.83415, 1.0, (1.883, 40.69)),  # 35
        (90.78891, d36, None),
        (75.84018, 6.377, (1.48749, 70.24)),
        (-90.18326, 0.121, None),
        (35.39937, 8.061, (1.43875, 94.66)),
        (-408.2532, 0.011, None),  # 40
        (48.83024, 1.0, (1.95375, 32.32)),
        (21.18049, 9.594, (1.53172, 48.84)),
        (69.62866, 3.17, None),
        (-555.38702, 6.373, (1.59522, 67.73)),
        (-24.97738, 1.0, (1.963, 24.11)),  # 45
        (52.40053, 12.0, None),
        (107.62256, 5.661, (1.89286, 20.36)),
        (-100.65637, 0.2, None),
        (0.0, 2.62, (1.51633, 64.14)),
        (0.0, 40.102, None),  # 50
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
