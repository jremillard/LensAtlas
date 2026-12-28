"""US11378781B2/embodiment-1: miniature camera lens, 6 elements, 5.851 mm, f/1.79. RayOptics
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
EPD = 5.851 / 1.79
HALF_FIELD = 37.6475

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (2.124, 1.025, (1.5439, 55.95)),
    (8.951, 0.171, None),
    (12.166, 0.323, (1.6713, 19.24)),
    (4.589, 0.448, None),  # 5
    (12.957, 0.375, (1.5835, 28)),
    (10.177, 0.296, None),
    (8.118, 0.4, (1.615, 25.92)),
    (10.93, 0.612, None),
    (23.466, 0.738, (1.5439, 55.95)),  # 10
    (-2.48, 0.411, None),
    (-5.595, 0.598, (1.5352, 56.12)),
    (2.378, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.77, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.015342, -2.3362e-04, 9.0797e-04, -2.3643e-03, 3.0077e-03, -1.9987e-03, 6.5584e-04, -9.1833e-05, 0.0, 0.0),
    3: (4.5883, -2.6471e-02, 1.2687e-02, -4.0646e-03, 4.8577e-04, -4.9378e-05, 4.144e-05, -1.4318e-05, 0.0, 0.0),
    4: (-3.826, -4.6266e-02, 4.036e-02, -1.4842e-02, 3.1862e-03, -3.8028e-04, 1.4634e-04, -2.3837e-05, 0.0, 0.0),
    5: (0.28098, -2.2856e-02, 2.9997e-02, 7.1762e-03, -2.3541e-02, 2.0709e-02, -8.7601e-03, 1.6903e-03, 0.0, 0.0),
    6: (21.445, -5.0618e-02, 3.4937e-02, -6.0403e-02, 5.8961e-02, -3.5912e-02, 1.1721e-02, -1.6126e-03, 0.0, 0.0),
    7: (8.9109, -6.8079e-02, 5.088e-02, -5.6032e-02, 3.6467e-02, -1.4847e-02, 3.1509e-03, -2.5833e-04, 0.0, 0.0),
    8: (1.1988, -8.8173e-02, 2.9236e-02, -8.4161e-03, -3.0498e-03, 3.712e-03, -1.2395e-03, 1.366e-04, 0.0, 0.0),
    9: (-6.1958, -7.232e-02, 1.2017e-02, 2.9259e-03, -5.5053e-03, 3.0474e-03, -7.1103e-04, 6.0276e-05, 0.0, 0.0),
    10: (0.0, -1.0825e-03, -1.7555e-02, 1.0194e-02, -4.826e-03, 1.5208e-03, -3.0237e-04, 3.763e-05, -2.6802e-06, 8.2569e-08),
    11: (-3.066, 3.1185e-02, -2.8604e-02, 1.4092e-02, -4.4012e-03, 8.9663e-04, -1.1513e-04, 8.6503e-06, -3.2579e-07, 3.9621e-09),
    12: (0.012494, -6.7456e-02, 1.8386e-02, -1.0328e-03, -2.0299e-04, 3.3549e-05, -1.0253e-06, -1.3185e-07, 1.1994e-08, -2.9666e-10),
    13: (-9.5226, -5.1549e-02, 1.8725e-02, -4.993e-03, 9.3779e-04, -1.2324e-04, 1.0948e-05, -6.2128e-07, 2.0259e-08, -2.8797e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
