"""US12601898B2/example-4: telephoto lens, 14 elements, 145.66 mm, f/8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.66 / 8.25
HALF_FIELD = 9.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.8206, 1.4997, (1.91082, 35.25)),  # 1
    (122.265, 0.1003, None),
    (19.8823, 3.7466, (1.497, 81.54)),
    (162.3934, 1.3658, None),
    (-49.3926, 1.5003, (1.79637, 47.2)),  # 5
    (155.6484, 2.046, (1.56506, 42.8)),
    (-39.5378, 0.1002, None),
    (40.0763, 1.9664, (1.91082, 35.25)),
    (13.2902, 3.1124, (1.497, 81.54)),
    (109.5285, 1.4995, None),  # 10
    (0.0, 1.5001, None),  # 11: stop
    (26.3386, 4.9422, (1.53325, 54.58)),
    (91.4493, 1.0004, (1.75791, 52.21)),
    (19.0967, 11.1792, None),
    (240.7391, 1.9254, (1.83768, 29.52)),  # 15
    (-13.0409, 1.5096, (1.816, 46.55)),
    (26.5756, 1.1175, None),
    (26.0718, 4.1994, (1.59335, 38.66)),
    (-12.9147, 1.5003, (1.62713, 60.11)),
    (35.9459, 1.5005, None),  # 20
    (51.6145, 2.6935, (1.62884, 35.12)),
    (-36.792, 3.3236, None),
    (-22.0356, 1.4004, (1.94595, 17.98)),
    (-70.9972, 33.9835, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.084633, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -4.4139451e-06, 4.5096851e-07, -5.470927e-09, 2.6265152e-11),
    22: (0.0, -1.1469551e-05, 3.5960617e-07, -3.6595035e-09, 1.6525355e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
