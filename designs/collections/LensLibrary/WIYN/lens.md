# Telescope, mirrors, 2 elements, 22004.5 mm, f/3.14 (WIYN)

- lens: LensLibrary/WIYN
- source: LensLibrary
- example: LensLibrary design WIYN
- type: telescope, mirrors
- elements: 2
- surfaces: conic, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 22004.5
- f_number: 3.14
- half_field_deg: 0.2
- wavelength_um: 0.55
- reading: LensLibrary

## Description

The 3.5 m WIYN telescope on Kitt Peak, a two-mirror Ritchey-Chretien system.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Semi-diameters are those of the Zemax file. They only limit rays where the remarks say so.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 7000.
- Fields, field angle in deg, in y: 0, 0.14, 0.2.
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 4300 | air | 3515 | blocks rays closer than 650 to the axis |
| 2 | -12253.5 | -4202.869 | mirror | 3502 | stop, conic |
| 3 | -5332 | 4202.869 | mirror | 1148 | conic |
| 4 | infinity | 2708.511447 | air | 489.2 | to the image |
| 5 | infinity |  |  | 77.1 | image |

| surface | K |
|---|---|
| 2 | -1.0708 |
| 3 | -3.74 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22004.5 | mm | 88 | printed | WIYN telescope specifications, wiyn.org |
| fno | focal length over the 3500 mm diameter of the real primary mirror |  | 6.289 |  | 0.0252 | printed | WIYN telescope specifications, wiyn.org |
| scale | plate scale |  | 9.372 | arcsec/mm | 0.0375 | printed | WIYN telescope specifications, wiyn.org |
| bf | distance from the vertex of the primary mirror (surface 4) to the paraxial image |  | 2706.81 | mm | 10.8 | printed | WIYN telescope specifications, wiyn.org |
| dist | distortion | 0.2 deg | 0.002 | % | 0.0003 | printed | WIYN telescope specifications, wiyn.org |
| zemax_f | focal length, magnitude, in the image medium |  | 22009.83 | mm | 22 | zemax | WIYN.txt |
| zemax_ih | largest distance of the top and bottom edge rays (Px = 0, Py = 1 and -1) from the center of the image surface, all fields and wavelengths |  | 77.10455 | mm | 0.771 | zemax | WIYN.txt |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lens data are from the [LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen
  (MIT license, Copyright (c) 2021 Nathan Hagen), files `zemax_files/WIYN.zmx` and
  `prescription_files/WIYN.txt`. They were converted by a script.
- The LensLibrary file has an entrance pupil of 7000 mm, twice the 3.5 m of the real telescope. It is
  kept, because the Zemax values hold for it. Only `fno` uses the real diameter.
- The aperture of surface 1 in the Zemax file also ends at a radius of 3500. The edge rays of `zemax_ih`
  ignore that.
- A second AI compared the numbers with the Zemax file and its report and corrected: remark of surface 1 (a
  central obscuration, not a hole). The printed values from wiyn.org were not looked up again.
