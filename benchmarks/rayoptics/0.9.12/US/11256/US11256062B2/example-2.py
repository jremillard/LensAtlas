"""US11256062B2/example-2: camera lens, 14 elements, 97.62 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 97.62 / 2.92
HALF_FIELD = 12.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.942, 6.92, (1.497, 81.5)),  # 1
    (436.947, 0.12, None),
    (65.294, 1.6, (1.89286, 20.4)),
    (37.377, 0.14, None),
    (35.679, 5.7, (1.58313, 59.4)),  # 5
    (-220.264, 1.69, None),
    (73.559, 1.1, (1.59349, 67)),
    (26.95, 4.2, None),
    (-86.908, 1.1, (1.804, 46.5)),
    (33.422, 2.57, (1.95906, 17.5)),  # 10
    (70.271, 18.27, None),
    (0.0, 1.03, None),  # 12: stop
    (60.792, 6.67, (1.497, 81.5)),
    (-27.31, 0.99, (1.673, 38.3)),
    (-65.219, 2.14, None),  # 15
    (-88.779, 2.15, (1.881, 40.1)),
    (-52.824, 19.86, None),
    (46.556, 1.0, (1.95375, 32.3)),
    (22.998, 5.8, (1.755, 52.3)),
    (-336.342, 1.0, None),  # 20
    (1033.026, 1.0, (1.48749, 70.2)),
    (33.675, 12.14, None),
    (-30.124, 1.45, (1.497, 81.5)),
    (53.591, 0.14, None),
    (39.693, 5.57, (1.51742, 52.4)),  # 25
    (-952.39, 18.86, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.49717e-06, -3.58259e-09, 9.47256e-13, -3.03188e-15),
    6: (0.0, 3.03399e-06, -4.06178e-09, 9.02518e-12, -9.90183e-15),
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
