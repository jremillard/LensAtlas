"""US9488801B1/embodiment-5: miniature camera lens, 4 elements, 3.499 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.499 / 2.23
HALF_FIELD = 39.4014

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.5229, 0.717, (1.515, 56.55)),  # 1: stop
    (-89.862389, 0.04, None),
    (15.692725, 0.29, (1.642, 22.46)),
    (3.936432, 0.488, None),
    (-2.697141, 0.968, (1.544, 56.09)),  # 5
    (-0.852819, 0.03, None),
    (90.0, 0.6, (1.515, 56.55)),
    (0.913606, 0.277, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1571382, -1.030087e-02, -8.288238e-02, 2.543792e-01, -6.701041e-01, 8.13879e-01, -5.558668e-01, 1.073077e-01, 0.0, 0.0),
    2: (-1063.089, -9.738365e-02, -2.249637e-01, -2.624638e-01, 1.916199e+00, -3.292123e+00, 2.574033e+00, -8.357221e-01, 0.0, 0.0),
    3: (-881.7809, -8.268257e-03, -5.266768e-02, -1.737835e+00, 8.257505e+00, -1.878466e+01, 2.553742e+01, -2.056678e+01, 8.916153e+00, -1.593755e+00),
    4: (10.16053, 6.737801e-02, 7.460937e-04, -3.774073e-01, 1.453412e+00, -2.444139e+00, 2.137602e+00, -7.36519e-01, 0.0, 0.0),
    5: (5.975077, 2.985012e-02, 2.374905e-02, -5.711311e-01, 2.078226e+00, -4.004345e+00, 4.945266e+00, -3.765965e+00, 1.57823e+00, -2.780493e-01),
    6: (-6.447877, -5.955323e-01, 1.590117e+00, -3.449292e+00, 5.226491e+00, -5.323991e+00, 3.573399e+00, -1.497312e+00, 3.516998e-01, -3.52088e-02),
    7: (0.0, -4.330723e-01, 2.910066e-01, -1.678774e-01, 5.804297e-02, -9.712275e-03, 1.825935e-03, -1.279563e-03, 4.270377e-04, -4.804801e-05),
    8: (-3.628721, -1.873545e-01, 1.191542e-01, -5.178869e-02, 1.065338e-02, 5.070161e-04, -7.535001e-04, 1.462378e-04, -9.673083e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
