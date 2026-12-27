"""US11314066B2/example-4: wide-angle lens, 17 elements, 22.7 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 22.7 / 2.92
HALF_FIELD = 45.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1059.3029, 1.0, (1.84666, 23.8)),  # 1
    (88.2318, 6.929, (1.90265, 35.72)),
    (403.3118, 0.2, None),
    (87.3429, 6.677, (1.816, 46.59)),
    (899.1448, 2.0, None),  # 5
    (145.1405, 1.0, (1.816, 46.59)),
    (21.3498, 7.013, None),
    (-93.6905, 1.0, (1.7725, 49.62)),
    (52.8889, 0.2, None),
    (40.8152, 5.067, (1.80518, 25.45)),  # 10
    (-74.961, 1.472, None),
    (-36.2791, 1.0, (1.804, 46.6)),
    (404.7262, 2.056, (2.00069, 25.46)),
    (-319.9567, 29.544, None),
    (0.0, 0.2, None),  # 15: stop
    (88.2548, 3.685, (1.804, 46.6)),
    (-54.7142, 1.284, None),
    (-30.7175, 1.0, (1.68893, 31.16)),
    (-74.0526, 0.2, None),
    (56.5407, 4.903, (1.71999, 50.27)),  # 20
    (-44.361, 4.918, None),
    (-36.9664, 1.0, (1.72342, 38.03)),
    (80.5817, 6.941, None),
    (573.8232, 6.525, (1.59349, 67)),
    (-22.0116, 1.0, (1.71736, 29.57)),  # 25
    (-42.4849, 12.867, None),
    (50.537, 6.205, (1.55332, 71.68)),
    (-153.3313, 7.757, None),
    (-95.1749, 3.228, (1.59551, 39.21)),
    (84.3183, 7.544, None),  # 30
    (40.566, 7.785, (1.59551, 39.21)),
    (180.717, 13.254842, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.07708e-06, -2.41884e-09, 5.80958e-12, -5.587e-15),
    28: (0.0, 2.10709e-06, 4.40633e-09, -1.52762e-11, 2.31569e-14),
    29: (0.0, -6.15448e-06, 7.32819e-09, -2.45254e-11, 3.72863e-14),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
