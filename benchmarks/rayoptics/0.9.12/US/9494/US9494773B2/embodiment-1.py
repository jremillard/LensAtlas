"""US9494773B2/embodiment-1: miniature camera lens, 5 elements, 3.81 mm, f/2.52. RayOptics 0.9.12.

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
EPD = 3.81 / 2.52
HALF_FIELD = 35.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.654, 0.549, (1.5351, 56.12)),
    (-6.619, 0.025, None),
    (12.424, 0.3, (1.6355, 23.91)),
    (2.211, 0.474, None),  # 5
    (-10.44, 0.416, (1.5351, 56.12)),
    (-3.131, 0.137, None),
    (-1.432, 0.354, (1.5351, 56.12)),
    (-1.588, 0.237, None),
    (2.324, 0.897, (1.5351, 56.12)),  # 10
    (1.386, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.802, 2.749e-02, 1.542e-02, -4.323e-02, -3.872e-02, -8.698e-03, 0.0, 0.0),
    3: (13.51, 8.503e-02, -2.531e-01, 2.421e-01, -1.266e-01, 6.959e-03, 0.0, 0.0),
    4: (0.0, 3.58e-02, -3.023e-02, -1.422e-01, 3.071e-01, -1.103e-01, 0.0, 0.0),
    5: (1.732, -5.643e-02, 2.019e-01, -3.714e-01, 3.347e-01, -7.921e-02, 0.0, 0.0),
    6: (2.721, -1.233e-01, -2.662e-02, 1.753e-01, -6.943e-02, -3.9e-02, -1.2e-04, 0.0),
    7: (0.0, -5.166e-02, -5.871e-02, 1.167e-01, -3.459e-02, -8.978e-05, -1.079e-04, 0.0),
    8: (-7.532, 9.012e-02, -2.566e-02, -7.473e-02, 7.815e-02, -2.09e-02, 1.201e-07, 0.0),
    9: (-7.834, -6.513e-02, 1.526e-01, -1.634e-01, 8.855e-02, -1.828e-02, 5.355e-04, 0.0),
    10: (0.0, -2.554e-01, 6.449e-02, -4.635e-03, 5.666e-05, -5.779e-05, -1.643e-08, 0.0),
    11: (-2.882, -1.41e-01, 6.493e-02, -2.209e-02, 4.791e-03, -5.93e-04, 3.281e-05, -2.714e-07),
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
