"""US11550125B2/embodiment-1: miniature camera lens, 4 elements, 2.967 mm, f/2.03. RayOptics
0.9.12.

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
EPD = 2.967 / 2.03
HALF_FIELD = 37.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.045, None),  # 1: stop
    (1.565, 0.684, (1.5444, 55.82)),
    (15.553, 0.124, None),
    (4.058, 0.307, (1.67, 19.39)),
    (2.714, 0.355, None),  # 5
    (-3.501, 0.917, (1.5444, 55.82)),
    (-0.636, 0.05, None),
    (-153.685, 0.402, (1.5444, 55.82)),
    (0.631, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.6341, 8.6109e-02, -1.3775e-01, 2.4361e-01, -8.6873e-01, 8.6892e-01, 2.1359e+00, -9.162e+00, 1.2223e+01, -6.0431e+00),
    3: (80.0, -3.7804e-01, -1.3894e-01, 1.4418e+00, -6.5325e+00, 2.1523e+01, -4.4069e+01, 5.1877e+01, -3.2335e+01, 8.244e+00),
    4: (-44.426, -3.2901e-01, -2.2262e-01, 4.8811e-01, 6.94e-01, 5.151e+00, -2.6036e+01, 4.3425e+01, -3.2749e+01, 9.5215e+00),
    5: (5.1625, -1.112e-01, -4.4553e-01, 2.3178e+00, -7.8559e+00, 2.2282e+01, -4.1235e+01, 4.5239e+01, -2.6885e+01, 6.7477e+00),
    6: (11.97, 7.6088e-02, -5.1489e-02, -7.5297e-01, 3.4899e+00, -9.3284e+00, 1.5568e+01, -1.5012e+01, 7.5643e+00, -1.5385e+00),
    7: (-4.5612, -2.4751e-01, 6.3121e-01, -1.8404e+00, 3.894e+00, -5.4741e+00, 4.8925e+00, -2.6124e+00, 7.5397e-01, -9.0312e-02),
    8: (-80.0, -6.2267e-02, -3.901e-01, 9.8214e-01, -1.3737e+00, 1.2142e+00, -6.6984e-01, 2.2301e-01, -4.1066e-02, 3.2192e-03),
    9: (-5.8537, -1.672e-01, 1.4037e-01, -1.0096e-01, 5.0739e-02, -1.7648e-02, 4.1563e-03, -6.3347e-04, 5.5618e-05, -2.0916e-06),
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
