"""US8611019B2/embodiment-1: zoom lens, 10 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (14.49, 3.6407, 41.0304, 17.5761, 1.758, 5.6245, 14.198856),
    2: (24.2341, 5.61663, None, 6.8883, 6.2404, 6.3287, 14.198674),
    3: (40.5306, 5.82424, None, 0.6, 13.2375, 8.0476, 14.197933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.14124e-04, -2.17647e-06, -2.07362e-07, 8.70694e-09, -1.38814e-10, 7.81896e-13),
    4: (0.0, 3.22844e-05, -1.06375e-06, -2.91334e-07, 1.19121e-08, -1.95844e-10, 1.18993e-12),
    7: (0.0, -5.57945e-05, 2.02775e-06, -9.66501e-08, 1.33632e-09, 0.0, 0.0),
    8: (0.0, 4.81637e-05, 1.45662e-06, -8.44238e-08, 1.27024e-09, 0.0, 0.0),
    15: (0.0, 1e-04, -8.84471e-07, -2.33778e-07, 7.22972e-09, 0.0, 0.0),
    16: (0.0, 1.18694e-04, 3.02878e-07, -3.23719e-07, 8.32838e-09, 0.0, 0.0),
    17: (0.0, 2.95647e-05, 3.23076e-06, -2.92716e-08, 1.81954e-10, -1.20803e-11, 1.28027e-13),
    18: (0.0, -2.77783e-06, 3.20395e-06, -6.70201e-08, 1.47522e-09, -2.5523e-11, 1.61216e-13),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.5281, 0.65, (1.91082, 35.2)),  # 1
        (8.5134, 5.255, None),
        (-16.6949, 0.4, (1.5825, 59.4)),
        (-1000.0, 0.2, None),
        (33.9159, 1.3211, (1.94595, 18)),  # 5
        (229.2526, d6, None),
        (11.9533, 2.2377, (1.772, 50)),
        (-77.8899, 1.0, None),
        (0.0, 2.1826, None),  # 9: stop
        (76.8651, 0.6462, (1.8061, 33.3)),  # 10
        (7.0258, 2.7887, (1.497, 81.6)),
        (-22.6265, 1.2, None),
        (38.5266, 1.2072, (1.53172, 48.8)),
        (-136.8308, d14, None),
        (-1379.0222, 0.5, (1.854, 40.4)),  # 15
        (13.3566, d16, None),
        (-35.5788, 1.2015, (1.54, 56)),
        (-32.0695, 0.2255, None),
        (27.456, 2.8958, (1.7495, 35)),
        (-1000.0, d20, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
