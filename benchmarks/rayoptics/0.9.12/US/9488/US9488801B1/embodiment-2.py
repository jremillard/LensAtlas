"""US9488801B1/embodiment-2: miniature camera lens, 4 elements, 3.482 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.482 / 2.2
HALF_FIELD = 40.7309

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (1.618984, 0.759, (1.544, 56.09)),
    (10.697639, 0.042, None),
    (5.17889, 0.238, (1.642, 22.46)),
    (3.197627, 0.504, None),  # 5
    (-2.470538, 0.983, (1.535, 56.07)),
    (-0.920237, 0.077, None),
    (2.904419, 0.482, (1.515, 56.55)),
    (0.774215, 0.365, None),
    (0.0, 0.2, (1.517, 64.13)),  # 10
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1152441, -4.507082e-02, 2.000155e-01, -7.132974e-01, 1.141823e+00, -9.623379e-01, 2.524847e-01, 0.0, 0.0, 0.0),
    3: (-6.466962, -2.655603e-01, -8.582998e-01, 3.601505e+00, -5.997327e+00, 4.748236e+00, -1.500314e+00, 0.0, 0.0, 0.0),
    4: (-20.09489, -1.562386e-01, -1.230106e+00, 4.884005e+00, -7.919087e+00, 6.259639e+00, -1.939904e+00, 0.0, 0.0, 0.0),
    5: (6.598891, 2.991276e-02, -4.000233e-01, 1.419484e+00, -2.10867e+00, 1.498087e+00, -3.836946e-01, 0.0, 0.0, 0.0),
    6: (5.396435, 9.264489e-02, -5.537761e-01, 1.919923e+00, -4.348389e+00, 6.075389e+00, -4.519205e+00, 1.387331e+00, 3.124122e-03, -2.015581e-03),
    7: (-1.350377, 6.861806e-02, 1.224484e-01, -8.675427e-01, 1.823309e+00, -2.146705e+00, 1.54591e+00, -6.646044e-01, 1.555718e-01, -1.523912e-02),
    8: (0.0, -1.83776e-01, -1.769283e-01, 4.489596e-01, -5.13878e-01, 3.501374e-01, -1.47304e-01, 3.724658e-02, -5.143568e-03, 0.0),
    9: (-3.169782, -1.510657e-01, 9.5012e-02, -4.28765e-02, 1.011704e-02, -4.116073e-04, -3.522061e-04, 7.50638e-05, -4.824882e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
