"""Camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, 4.94611e-05, 0.0, -4.87911e-06, 1.71412e-08, 4.46202e-10, 4.61797e-12, 3.48215e-14, 1.86574e-16, 2.30924e-19),
    9: (0.0, 0.00235661, 0.0, -3.60474e-06, 7.93398e-07, -3.28026e-08, -2.2999e-10, 6.11902e-12, 8.99651e-13, 1.70282e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.422, 9.33, 1.6228),  # 1
    (70.625, 3.33, None),
    (-93.604, 2.67, 1.84666),
    (46.465, 3.0, None),
    (56.339, 4.5, 1.5927),  # 5
    (-31.977, 1.17, 1.7495),
    (-42.929, 18.95, None),
    (-15.685, 3.33, 1.6968),
    (-20.13, 46.41, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
