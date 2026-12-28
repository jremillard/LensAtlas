"""US11016274B2/embodiment-5: wide-angle lens, 13 elements, 16.04 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 16.04 / 1.83
HALF_FIELD = 53.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (786.437, 2.32, (1.58913, 61.1)),  # 1
    (23.317, 15.33, None),
    (71.543, 1.88, (1.9027, 31)),
    (27.499, 9.4, None),
    (-43.005, 1.55, (1.59522, 67.7)),  # 5
    (48.162, 8.83, (1.83481, 42.7)),
    (-77.046, 0.98, None),
    (54.835, 5.79, (1.9027, 31)),
    (-95.058, 2.21, None),
    (3175.719, 3.83, (1.79952, 42.2)),  # 10
    (-46.62, 1.5, (1.51742, 52.4)),
    (19.625, 4.05, None),
    (-76.613, 2.15, (1.53172, 48.8)),
    (76.613, 0.2, None),
    (22.214, 7.76, (1.497, 81.5)),  # 15
    (-32.303, 1.31, None),
    (0.0, 2.0, None),  # 17: stop
    (-49.363, 6.36, (1.497, 81.5)),
    (-13.786, 1.28, (1.8919, 37.1)),
    (-211.156, 0.19, None),  # 20
    (39.341, 11.42, (1.497, 81.5)),
    (-22.949, 0.2, None),
    (4718.395, 4.46, (1.51633, 64.1)),
    (-46.591, 38.8, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 5.99992e-04, 1.67796e-05, -2.20331e-06, 5.86457e-09, 5.15079e-09, -2.15196e-10, 4.65403e-12, -1.08763e-13, 2.13928e-15, -2.41298e-17, 6.95942e-19, 4.42912e-20, -3.50094e-21, 5.70796e-23),
    2: (0.0, 7.84002e-04, -3.71091e-05, 6.90148e-06, -8.73918e-07, 5.32361e-08, -9.88783e-10, -8.15822e-11, 2.232e-12, 3.88751e-13, -2.89392e-14, 9.52296e-16, -3.68758e-17, 1.41849e-18, -2.10976e-20),
    4: (-1.02116, 0.0, 1.9902e-05, 0.0, 9.13097e-08, 0.0, -4.19364e-10, 0.0, 4.19927e-12, 0.0, -8.52278e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-2.76235, 8.9451e-05, -4.54952e-05, 1.31633e-05, -1.97684e-06, 1.0273e-07, 1.19439e-08, -2.07058e-09, 7.4203e-11, 7.301e-12, -1.01709e-12, 6.91457e-14, -3.60216e-15, 1.28874e-16, -2.09629e-18),
    23: (-341516000.0, 0.0, -2.11548e-05, 0.0, 1.49873e-08, 0.0, -1.43662e-09, 0.0, 2.15496e-11, 0.0, -1.81946e-13, 0.0, 7.76009e-16, 0.0, -1.34321e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
