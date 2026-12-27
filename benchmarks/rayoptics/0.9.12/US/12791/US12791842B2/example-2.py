"""US12791842B2/example-2: camera lens, 10 elements, 28.824 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 28.824 / 2.91
HALF_FIELD = 38.029

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-67.65263, 0.8, (1.53172, 48.78)),  # 1
    (18.07229, 1.03, None),
    (19.61204, 2.3, (1.804, 46.6)),
    (0.0, 1.0, None),
    (0.0, 4.85, None),  # 5: stop
    (39.03942, 3.0, (2.001, 29.12)),
    (-14.018, 0.7, (1.80518, 25.45)),
    (44.52125, 3.457, None),
    (-11.08066, 0.9, (1.80809, 22.74)),
    (-29.93301, 0.15, None),  # 10
    (0.0, 6.55, (1.804, 46.6)),
    (-17.50329, 0.14, (1.56093, 36.64)),
    (-16.27553, 4.45, None),
    (-26.85154, 2.0, (1.53113, 55.73)),
    (-28.96313, 0.2, None),  # 15
    (0.0, 4.5, (1.804, 46.6)),
    (-36.85132, 3.7, None),
    (-34.46648, 1.2, (1.64769, 33.73)),
    (173.14403, 11.223, None),
    (0.0, 1.6, (1.5168, 63.88)),  # 20
    (0.0, 0.859671, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    13: (0.0, 2.85655e-05, -1.38279e-08, 5.79289e-10, 9.06875e-13, -2.2576e-15, 1.3307e-17),
    14: (0.0, 2.41081e-05, 9.24872e-08, -6.64821e-10, 1.30136e-12, 8.8976e-16, 0.0),
    15: (0.0, 3.97489e-05, 2.41498e-07, -1.14609e-09, 2.49848e-12, -2.3864e-15, 0.0),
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
