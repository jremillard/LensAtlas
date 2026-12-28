"""US12687709B2/example-3: telephoto lens, 16 elements, 112.7 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 112.7 / 2.92
HALF_FIELD = 10.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (355.1676, 3.588, (1.83327, 42.78)),  # 1
    (-285.0651, 4.067, None),
    (69.2281, 2.242, (1.85451, 25.15)),
    (35.8609, 7.035, (1.59319, 67.9)),
    (290.9476, 0.2, None),  # 5
    (51.7012, 5.811, (1.59319, 67.9)),
    (490.4661, 2.233, None),
    (-343.8397, 1.159, (1.5186, 69.89)),
    (43.0965, 5.534, None),
    (235.9802, 1.189, (1.72047, 34.71)),  # 10
    (32.9473, 2.618, (1.94594, 17.98)),
    (56.6601, 23.545, None),
    (0.0, 22.608, None),  # 13: stop
    (126.3547, 2.4, (1.83369, 42.76)),
    (-603.5933, 0.22, None),  # 15
    (69.9801, 1.1, (1.85451, 25.15)),
    (34.331, 5.8, (1.59319, 67.9)),
    (-90.9674, 3.338, None),
    (219.3497, 1.198, (1.9418, 30.88)),
    (48.5362, 2.0, None),  # 20
    (113.6761, 1.2, (1.5186, 69.89)),
    (26.146, 3.256, (1.94594, 17.98)),
    (34.4512, 3.0, None),
    (38.6884, 1.1, (2.00069, 25.46)),
    (23.5045, 7.441, (1.8061, 40.97)),  # 25
    (293.6016, 19.2, None),
    (-20.7242, 2.129, (1.5168, 64.13)),
    (-33.3932, 18.233138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -7.80076e-08, 7.83037e-11, -1.44363e-13, 0.0, 0.0),
    27: (0.0, 1.27301e-05, 1.49611e-08, 9.59928e-12, -4.03456e-15, 3.2657e-16),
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
