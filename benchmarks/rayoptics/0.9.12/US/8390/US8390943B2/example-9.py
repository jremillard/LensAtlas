"""Camera lens, 7 elements, 18.26 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (1e10, 2.49, 15.38),
    2: (149.97, 6.63, 11.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (16.282, 4.4797e-08, -4.18587e-08, 0.0),
    11: (-0.143, -2.55896e-05, 6.06481e-08, -4.60179e-10),
    12: (-1.287, 1.85888e-05, 1.6878e-09, 0.0),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (64.053, 2.0, 1.53071),  # 1
        (171.562, 0.7, None),
        (-183.02, 0.7, 1.48749),
        (11.398, 4.16, None),
        (23.95, 1.86, 1.834),  # 5
        (-79.853, 1.05, None),
        (0.0, 4.71, None),
        (-9.271, 1.41, 1.75211),
        (-80.0, 5.59, 1.72916),
        (-11.558, 0.17, None),  # 10
        (29.822, 2.7, 1.58313),
        (-26.108, d12, None),
        (-322.51, 1.0, 1.84666),
        (87.0, d14, None),
        (0.0, 4.05, 1.51633),  # 15
        (0.0, 2.06, None),  # 16
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
