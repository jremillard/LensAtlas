"""US11262549B2/embodiment-3: miniature camera lens, 7 elements, 5.254 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.254 / 1.9
HALF_FIELD = 36.945

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (2.34, 0.368, (1.5439, 55.95)),
    (3.292, 0.141, None),
    (7.671, 0.528, (1.5439, 55.95)),
    (-9.238, 0.055, None),  # 5
    (3.284, 0.355, (2.154, 17.15)),
    (2.624, 0.455, None),
    (-10.859, 0.359, (1.6397, 23.53)),
    (9.908, 0.035, None),
    (7.529, 0.817, (1.5439, 55.95)),  # 10
    (-3.117, 1.259, None),
    (-286.892, 0.536, (1.5672, 37.49)),
    (3.5, 0.044, None),
    (4.696, 0.623, (2.154, 17.15)),
    (3.841, 0.248, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.9745e-02, -8.7874e-03, 5.1439e-04, -3.0594e-03, 1.3058e-03, 1.2674e-04, -7.7209e-05),
    3: (0.0, -4.1555e-02, -9.1554e-03, 1.6915e-03, 1.7709e-03, 1.1259e-03, -7.8238e-05, -4.6283e-05),
    4: (0.0, -2.2916e-02, -8.3735e-04, 3.2472e-03, 2.0538e-03, -4.9491e-04, 2.3529e-05, 3.72e-05),
    5: (0.0, -5.0134e-03, -4.8783e-03, 9.7107e-04, -7.6459e-04, -4.2099e-04, 3.0973e-04, -1.3206e-05),
    6: (0.0, -1.7867e-02, -5.8593e-03, -2.345e-03, 6.096e-03, -2.0047e-03, 5.4046e-04, -1.2313e-04),
    7: (0.0, -1.9212e-02, -1.9078e-02, 2.9042e-02, -3.2553e-02, 2.6651e-02, -1.0246e-02, 1.4763e-03),
    8: (0.0, -4.7321e-02, 4.2489e-02, -6.4822e-02, 5.1439e-02, -2.1973e-02, 6.6615e-03, -1.2632e-03),
    9: (0.0, -1.86e-01, 2.2792e-01, -1.9468e-01, 1.1329e-01, -4.1171e-02, 8.0909e-03, -6.2741e-04),
    10: (0.0, -1.7883e-01, 2.2025e-01, -1.547e-01, 7.6027e-02, -2.5396e-02, 5.0319e-03, -4.4057e-04),
    11: (0.0, -5.4648e-03, -1.4085e-04, 1.1817e-02, -7.9492e-03, 3.3595e-03, -7.4218e-04, 5.9655e-05),
    12: (0.0, -8.5154e-02, 2.1782e-02, -6.9771e-03, 3.3306e-03, -1.0986e-03, 1.8161e-04, -1.141e-05),
    13: (0.0, -4.4194e-02, 1.2519e-02, -4.8249e-03, 1.228e-03, -1.7493e-04, 1.2614e-05, -3.5978e-07),
    14: (0.0, -1.9847e-02, 5.4685e-03, -2.0247e-03, 4.4993e-04, -5.4217e-05, 3.2997e-06, -7.9837e-08),
    15: (0.0, -4.6368e-02, 1.3643e-02, -3.094e-03, 4.3673e-04, -3.6763e-05, 1.6782e-06, -3.2156e-08),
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
