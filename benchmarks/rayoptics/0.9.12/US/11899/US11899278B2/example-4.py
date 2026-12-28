"""US11899278B2/example-4: telephoto lens, 13 elements, 130.957 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 130.957 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (91.4472, 5.8805, (1.61997, 63.88)),  # 1
    (182.0945, 0.4, None),
    (47.0377, 11.5, (1.437, 95.1)),
    (97.0443, 2.0873, None),
    (55.6824, 2.8955, (2.001, 29.13)),  # 5
    (37.2222, 0.9793, None),
    (39.2118, 11.5, (1.55032, 75.5)),
    (143.303, 1.7386, None),
    (72.9931, 5.6237, (1.58313, 59.38)),
    (196.3695, 3.0, None),  # 10
    (122.903, 3.0582, (1.95906, 17.47)),
    (442.0137, 1.9, (1.8042, 46.5)),
    (37.1784, 4.6215, None),
    (131.0165, 1.6, (1.72916, 54.67)),
    (60.4066, 18.1666, None),  # 15
    (0.0, 12.4024, None),  # 16: stop
    (80.3111, 1.25, (1.74077, 27.76)),
    (42.3231, 5.5, (1.61997, 63.88)),
    (-87.2511, 11.8342, None),
    (253.3744, 9.7391, (1.8061, 33.27)),  # 20
    (-64.8939, 1.29, (1.51742, 52.15)),
    (76.3988, 5.0, None),
    (-65.7371, 1.28, (1.7433, 49.22)),
    (-473.4994, 18.0724, None),
    (0.0, 2.5, (1.5168, 64.2)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.244522e-06, -3.451236e-10, -5.801672e-14, 9.08222e-17),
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
