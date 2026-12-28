"""US11061205B2/embodiment-2: miniature camera lens, 6 elements, 4.265 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.265 / 1.9
HALF_FIELD = 39.465

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.315, None),  # 1: stop
    (1.899, 0.403, (1.679, 70.001)),
    (3.169, 0.141, None),
    (6.324, 0.456, (1.641, 70)),
    (33.275, 0.06, None),  # 5
    (6.75, 0.446, (2.098, 27.539)),
    (3.254, 0.185, None),
    (7.525, 0.422, (1.552, 68.437)),
    (-10.707, 0.407, None),
    (-5.232, 0.301, (2.099, 35.982)),  # 10
    (-10.655, 0.262, None),
    (1.417, 0.914, (1.559, 40)),
    (1.523, 0.612, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.608, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18544, -1.2955096e-02, 6.106614e-03, -1.2580614e-02, 1.4678634e-02, -9.67275e-03, 3.965456e-03, -1.081531e-03),
    3: (3.4251, -2.0759999e-02, -4.823534e-02, 3.7919533e-02, 5.945225e-03, -1.2789696e-02, 3.7554e-03, -1.459157e-03),
    4: (7.5438, 2.0926821e-02, -3.1466819e-02, 8.446363e-03, 4.264702e-02, -2.5063157e-02, 1.2844e-05, 7.16206e-04),
    5: (711.88, 1.443559e-03, 3.3584002e-02, -1.1705262e-01, 7.5816641e-02, 1.3132468e-02, -1.6384281e-02, -5.40223e-04),
    6: (24.87, -7.972639e-02, 1.7772885e-02, -3.9708132e-02, -3.6039604e-02, 8.4348067e-02, -3.1907964e-02, 1.81901e-04),
    7: (-19.913, -5.65688e-03, 4.0352165e-02, -1.4603363e-01, 1.9461966e-01, -1.2516115e-01, 3.3948726e-02, -6.06407e-04),
    8: (-40.988, -1.471215e-02, 3.78509e-04, 6.8632198e-02, -6.2754251e-02, -3.758474e-03, 2.6787606e-02, -9.724667e-03),
    9: (53.163, -9.126104e-03, -8.053106e-02, 1.273326e-01, -9.6306336e-02, 4.2346426e-02, -7.132326e-03, -3.14422e-04),
    10: (-12.536, 1.0874363e-01, -2.8287574e-01, 3.9252915e-01, -4.3964889e-01, 3.0478683e-01, -1.1599626e-01, 1.8109453e-02),
    11: (-3.0321, -1.1257106e-01, 2.0624785e-01, -2.6271666e-01, 1.7456454e-01, -6.5173416e-02, 1.27e-02, -9.74e-04),
    12: (-9.6136, -1.1257106e-01, 2.9532743e-02, -3.484065e-03, 3.59117e-05, 4.49e-05, 2.5e-06, -1.02e-06),
    13: (-4.4212, -1.2140278e-01, 1.9004374e-02, -2.812888e-03, 1.74153e-04, 2.03e-06, -7.01e-07, 2.08e-08),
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
