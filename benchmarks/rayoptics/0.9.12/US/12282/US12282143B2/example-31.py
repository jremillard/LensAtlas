"""US12282143B2/example-31: zoom lens, 18 elements, 28.85 to 97.04 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d20, d25
    1: (28.85, 4.12, 43.5, 0.69, 41.26, 1.5, 42.73),
    2: (97.04, 4.12, None, 41.12, 0.83, 25.13, 19.09),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 4.3170574e-06, -3.0068346e-09, -2.7880431e-12, 1.5012863e-14, -7.358769e-18, -9.2112185e-22, 7.4324474e-25, -5.9324573e-26, 6.9756794e-29),
    9: (0.0, -3.8021268e-06, 8.8663854e-09, -1.2939756e-10, 4.8042301e-13, 3.759249e-16, -8.9338225e-18, -9.6162541e-22, 1.732451e-22, -3.6392882e-25),
    16: (0.0, -1.795625e-06, 5.5116158e-09, -9.6206246e-12, -5.8693223e-15, 1.0561073e-16, 4.7626638e-20, -1.7154521e-21, 7.0595285e-25, -5.0286142e-27),
    17: (0.0, 6.9107254e-06, 5.2398789e-09, -7.693521e-12, 1.9707767e-14, 1.0104548e-17, -1.6531387e-19, -4.2482799e-22, -1.4938644e-24, -3.0002155e-27),
    26: (0.0, 1.2502632e-06, 4.3534218e-09, -4.251227e-13, 3.0976167e-14, -1.5953685e-17, 4.6951807e-20, -3.0844091e-22, 1.6949843e-25, -3.5909947e-28),
    27: (0.0, 2.7680697e-06, 1.0094574e-09, 8.1656847e-12, -7.7729544e-16, 3.4090751e-17, 9.2993215e-23, -1.6952562e-26, -5.9472316e-25, 1.9345689e-28),
}  # fmt: skip


def rows(d7, d14, d20, d25):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-283.9412, 3.2854, (1.85883, 30)),  # 1
        (205.2252, 14.2125, (1.5995, 65.57)),
        (-160.4345, 0.0291, None),
        (121.7067, 4.945, (1.8485, 43.79)),
        (258.1583, 0.03, None),  # 5
        (73.5167, 6.0813, (1.755, 52.34)),
        (129.3337, d7, None),
        (345.0863, 2.5001, (1.85135, 40.1)),
        (20.4365, 15.6899, None),
        (-22.7828, 2.8729, (1.6956, 59.05)),  # 10
        (651.5302, 0.0264, None),
        (137.5738, 6.779, (1.5927, 35.27)),
        (-29.0688, 1.4995, (1.43875, 94.66)),
        (-35.2876, d14, None),
        (0.0, 0.9991, None),  # 15: stop
        (40.9429, 6.574, (1.4971, 81.56)),
        (-87.6961, 3.4015, None),
        (69.604, 2.356, (1.9165, 31.6)),
        (30.8534, 11.589, (1.497, 81.61)),
        (-37.6293, d20, None),  # 20
        (-59.3266, 2.1102, (1.6516, 58.62)),
        (24.1792, 4.8297, (1.61293, 36.96)),
        (-51.3195, 0.0291, None),
        (-404.2212, 0.9994, (1.6968, 55.53)),
        (46.4692, d25, None),  # 25
        (-92.6082, 5.2133, (1.4588, 89.95)),
        (-33.5859, 0.0291, None),
        (104.053, 12.9002, (1.5941, 60.47)),
        (-26.3512, 1.8567, (1.9165, 31.6)),
        (-638.4171, 9.0472, None),  # 30
        (-83.0976, 6.1366, (1.43875, 94.66)),
        (-36.7462, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 20.9321, None),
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
