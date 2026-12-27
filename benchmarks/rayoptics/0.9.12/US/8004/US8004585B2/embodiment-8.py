"""US8004585B2/embodiment-8: zoom lens, 19 elements, 14.5 to 120.628 mm, f/4.12 to 5.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d25, d33
    1: (14.5, 4.12045, 40.3065, 0.6, 2.9, 24.5466, 2.786, 14.949525),
    2: (45.7985, 4.9608, None, 22.5177, 3.8, 9.4198, 2.8949, 33.174643),
    3: (120.6276, 5.80028, None, 43.8164, 7.1, 2.17, 4.4274, 43.266752),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, 4.31647e-05, -1.18892e-07, 1.91929e-09, -1.91817e-11, 0.0),
    27: (0.0, -4.60035e-05, -2.87752e-07, -6.89809e-09, -8.47311e-11, 6.07866e-13),
}  # fmt: skip


def rows(d5, d11, d13, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.0638, 1.2, (1.84666, 23.8)),  # 1
        (44.8246, 4.944, (1.497, 81.6)),
        (179.324, 0.2, None),
        (56.2168, 3.9993, (1.7725, 49.6)),
        (235.4477, d5, None),  # 5
        (40.8545, 1.0, (1.90366, 31.3)),
        (12.0417, 5.6607, None),
        (-46.8775, 0.7, (1.8061, 33.3)),
        (49.7408, 0.2, None),
        (22.4768, 3.6346, (1.94595, 18)),  # 10
        (-94.6274, d11, None),
        (-23.499, 0.7, (1.8042, 46.5)),
        (-836.2103, d13, None),
        (0.0, 1.17, None),  # 14: stop
        (17.3823, 2.4335, (1.694, 56.3)),  # 15
        (-68.5539, 0.3, None),
        (12.8575, 3.2796, (1.618, 63.4)),
        (-39.587, 0.01, (1.56732, 42.8)),
        (-39.587, 1.989, (1.8061, 33.3)),
        (10.0663, 0.9604, None),  # 20
        (31.3876, 2.2719, (1.48749, 70.4)),
        (-19.3889, 1.0519, None),
        (-531.4726, 1.915, (1.84666, 23.8)),
        (-12.1342, 0.7, (1.8061, 33.3)),
        (18.7577, d25, None),  # 25
        (-86.827, 1.7887, (1.5176, 63.5)),
        (-15.6855, 1.8431, None),
        (-10.9809, 0.7, (1.8042, 46.5)),
        (-22.084, 0.2, None),
        (26.9498, 4.2247, (1.51742, 52.1)),  # 30
        (-12.3208, 0.01, (1.56732, 42.8)),
        (-12.3208, 0.7, (1.8042, 46.5)),
        (-27.2743, d33, None),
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
