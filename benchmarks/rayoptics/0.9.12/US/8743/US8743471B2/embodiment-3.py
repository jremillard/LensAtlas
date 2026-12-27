"""US8743471B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.49, 3.64035, 40.0343, 19.8657, 2.0487, 6.0271, 14.198341),
    2: (24.2339, 5.61714, None, 7.8824, 6.2078, 7.4275, 14.198098),
    3: (40.5303, 5.82436, None, 0.6, 12.9237, 9.2073, 14.197318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.78291e-05, -3.38646e-06, 4.55802e-08, -3.51518e-10),
    4: (0.0, 3.22844e-05, -3.38302e-06, 4.32082e-08, -3.04902e-10),
    7: (0.0, -3.90952e-05, 1.24439e-06, -5.28256e-08, 7.33511e-10),
    8: (0.0, 4.15736e-05, 1.04515e-06, -5.13579e-08, 7.66552e-10),
    15: (0.0, 1e-04, -6.78629e-06, 1.21372e-07, 1.39852e-10),
    16: (0.0, 1.23134e-04, -6.69164e-06, 9.18276e-08, 1.44103e-10),
    17: (0.0, -2.10511e-05, 4.47712e-07, -8.11996e-10, -3.09462e-11),
    18: (0.0, -3.28057e-05, 1.25071e-07, 4.40036e-09, -5.42982e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.6051, 0.75, (1.91082, 35.2)),  # 1
        (9.6404, 5.4081, None),
        (-20.7912, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (31.431, 1.3814, (1.94595, 18)),  # 5
        (114.8367, d6, None),
        (12.261, 2.0848, (1.772, 50)),
        (-169.2236, 1.0, None),
        (0.0, 2.1703, None),  # 9: stop
        (42.5636, 0.9343, (1.8061, 33.3)),  # 10
        (7.0569, 2.639, (1.497, 81.6)),
        (-26.912, 1.5, None),
        (44.0987, 1.248, (1.53172, 48.8)),
        (-221.4626, d14, None),
        (-176.4589, 0.3, (1.81, 41)),  # 15
        (13.2475, d16, None),
        (46.5678, 3.3626, (1.81, 41)),
        (-48.0834, d18, None),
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
